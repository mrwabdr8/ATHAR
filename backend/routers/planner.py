import json

from hashlib import sha256
from datetime import datetime, timezone

from fastapi import APIRouter, Query, Response, HTTPException

from backend.config import INFLUXDB_BUCKET, INFLUXDB_ORG

from backend.database.connections import (
    mongo_db,
    neo4j_driver,
    influx_client,
    pinecone_index
)

from backend.routers.search import get_model
from backend.routers.heritage import get_cached_data

router = APIRouter(tags=["Smart Trip Planner"])


@router.get("/planner")
def smart_planner(
    response: Response,
    city_id: str,
    budget: float = Query(gt=0),
    hours: float = Query(gt=0, le=24),
    interests: str = Query(min_length=2),
    participants: int = Query(default=1, ge=1, le=100)
):

    db = mongo_db

    # 1. MongoDB: City and Sites

    city = db.cities.find_one({"_id": city_id})

    if not city:
        raise HTTPException(404, "City not found")

    sites = {
        site["_id"]: site
        for site in db.sites.find({
            "city_id": city_id
        })
    }

    site_ids = list(sites)

    # 2. Pinecone: Semantic Search

    def semantic_scores():

        vector = get_model().encode(
            interests,
            normalize_embeddings=True
        ).tolist()

        result = pinecone_index.query(
            namespace="heritage-sites",
            vector=vector,
            top_k=20,
            include_metadata=True,
            filter={
                "city_id": {"$eq": city_id}
            }
        )

        return {
            match.id: float(match.score)
            for match in result.matches
        }

    # 3. Redis: Cache Search Results

    cache_hash = sha256(
        f"{city_id}:{interests}".encode("utf-8")
    ).hexdigest()

    scores = get_cached_data(
        f"api:v1:planner:semantic:{cache_hash}",
        semantic_scores,
        response
    )

    # 4. Neo4j: Guides and Nearby Sites

    graph_query = """
    MATCH (s:Site)
    WHERE s.id IN $site_ids

    OPTIONAL MATCH (s)-[:NEAR]-(n:Site)

    WITH s, collect(DISTINCT n.id) AS nearby

    OPTIONAL MATCH (g:Guide)-[:COVERS]->(s)

    RETURN s.id AS site_id,
           nearby,
           collect(DISTINCT g.id) AS guides
    """

    with neo4j_driver.session() as session:

        graph = {
            row["site_id"]: row
            for row in session.run(
                graph_query,
                site_ids=site_ids
            ).data()
        }

    # 5. InfluxDB: Historical Popularity

    flux = f'''
    from(bucket: {json.dumps(INFLUXDB_BUCKET)})
      |> range(start: -90d)
      |> filter(fn: (r) =>
          r._measurement == "tourism_activity" and
          r._field == "count" and
          r.event_type =~ /visit/ and
          exists r.site_id
      )
      |> group(columns: ["site_id"])
      |> sum()
    '''

    tables = influx_client.query_api().query(
        query=flux,
        org=INFLUXDB_ORG
    )

    popularity = {
        record.values["site_id"]: int(record.get_value())
        for table in tables
        for record in table.records
    }

    max_visits = max(popularity.values(), default=1) or 1

    # 6. Find Available Tours

    tours = list(db.tours.find({
        "site_ids": {"$in": site_ids},
        "available_seats": {"$gte": participants}
    }))

    plans = []

    for tour in tours:

        raw_price = tour.get(
            "price",
            tour.get("price_per_person")
        )

        raw_duration = tour.get(
            "duration_minutes",
            tour.get("duration_min")
        )

        if raw_price is None or raw_duration is None:
            continue

        price = float(raw_price) * participants
        duration = int(raw_duration)

        scheduled = tour.get("scheduled_at")

        if scheduled:

            if scheduled.tzinfo is None:
                scheduled = scheduled.replace(
                    tzinfo=timezone.utc
                )

            if scheduled <= datetime.now(timezone.utc):
                continue

        else:
            continue

        if price > budget or duration > hours * 60:
            continue

        included = tour.get("site_ids", [])

        if not included:
            continue

        if any(sid not in sites for sid in included):
            continue

        semantic = sum(
            max(0, min(1, scores.get(sid, 0)))
            for sid in included
        ) / len(included)

        historical = sum(
            popularity.get(sid, 0) / max_visits
            for sid in included
        ) / len(included)

        graph_score = sum(
            tour["guide_id"] in graph.get(
                sid, {}
            ).get("guides", [])
            for sid in included
        ) / len(included)

        # Weighted Recommendation Score

        score = (
            0.65 * semantic +
            0.20 * historical +
            0.15 * graph_score
        )

        guide = db.providers.find_one({
            "_id": tour["guide_id"]
        })

        nearby_ids = set()

        for sid in included:
            nearby_ids.update(
                graph.get(sid, {}).get("nearby", [])
            )

        nearby_ids.difference_update(included)

        nearby_sites = list(db.sites.find({
            "_id": {"$in": sorted(nearby_ids)},
            "city_id": city_id
        }))

        plans.append({
            "tour_id": tour["_id"],
            "tour_name": tour.get("name", tour["_id"]),
            "guide": guide,
            "sites": [
                sites[sid] for sid in included
            ],
            "nearby_suggestions": nearby_sites,
            "total_price": round(price, 2),
            "remaining_budget": round(budget - price, 2),
            "duration_minutes": duration,
            "available_seats": tour["available_seats"],
            "scheduled_at": scheduled,
            "historical_visits": sum(
                popularity.get(sid, 0)
                for sid in included
            ),
            "recommendation_score": round(score, 4),
            "currency": "ILS"
        })

    plans.sort(
        key=lambda plan: (
            -plan["recommendation_score"],
            plan["total_price"]
        )
    )

    suggested_sites = sorted(
        sites.values(),
        key=lambda site: scores.get(site["_id"], 0),
        reverse=True
    )

    # 7. Return Final Recommendation

    return {
        "city": city,
        "budget": budget,
        "hours": hours,
        "interests": interests,
        "participants": participants,
        "total_plans": len(plans),
        "recommended_plan": plans[0] if plans else None,
        "alternatives": plans[1:5],
        "suggested_sites": suggested_sites[:5],
        "databases_used": [
            "MongoDB",
            "Redis",
            "Neo4j",
            "InfluxDB",
            "Pinecone"
        ]
    }