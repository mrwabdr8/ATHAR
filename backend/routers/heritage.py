
import json

from fastapi import APIRouter, Response, HTTPException
from fastapi.encoders import jsonable_encoder
from redis.exceptions import RedisError

from backend.database.connections import (
    mongo_db,
    redis_client
)

router = APIRouter(tags=["Heritage"])

CACHE_TTL = 300


# Redis Cache

def get_cached_data(key, fetch_data, response):

    try:
        cached = redis_client.get(key)

        if cached:
            value = json.loads(cached)
            if not key.endswith(":details") or "top_reviews" in value:
                response.headers["X-Cache"] = "HIT"
                return value

    except (RedisError, ValueError):
        pass

    data = jsonable_encoder(fetch_data())

    try:
        redis_client.setex(
            key,
            CACHE_TTL,
            json.dumps(data, ensure_ascii=False)
        )

        response.headers["X-Cache"] = "MISS"

    except RedisError:

        response.headers["X-Cache"] = "BYPASS"

    return data


# Get Cities

@router.get("/cities")
def get_cities(response: Response):

    def fetch():

        cities = list(
            mongo_db.cities.find().sort("_id", 1)
        )

        return {
            "total": len(cities),
            "cities": cities
        }

    return get_cached_data(
        "api:v1:cities",
        fetch,
        response
    )


# Get Heritage Sites

@router.get("/sites")
def get_sites(
    response: Response,
    city_id: str | None = None,
    category: str | None = None
):

    query = {}

    if city_id:
        query["city_id"] = city_id

    if category:
        query["category"] = category

    def fetch():

        sites = list(
            mongo_db.sites.find(query).sort("_id", 1)
        )

        return {
            "total": len(sites),
            "sites": sites
        }

    key = "api:v1:sites:" + json.dumps(
        query,
        sort_keys=True
    )

    return get_cached_data(
        key,
        fetch,
        response
    )


# Get Single Site

@router.get("/sites/{site_id}")
def get_site(
    site_id: str,
    response: Response
):

    def fetch():

        site = mongo_db.sites.find_one({
            "_id": site_id
        })

        if not site:
            raise HTTPException(
                404,
                "Site not found"
            )

        return site

    return get_cached_data(
        f"api:v1:site:{site_id}",
        fetch,
        response
    )


# ==================================================
# INTEGRATED SITE DETAILS
# ==================================================

import re
import logging

from fastapi import Response, HTTPException

from backend.config import (
    INFLUXDB_BUCKET,
    INFLUXDB_ORG
)

from backend.database.connections import (
    mongo_db,
    neo4j_driver,
    influx_client,
    pinecone_index
)

logger = logging.getLogger(__name__)


@router.get("/sites/{site_id}/details")
def get_integrated_site_details(
    site_id: str,
    response: Response
):

    if not re.fullmatch(r"S[0-9]+", site_id):

        raise HTTPException(
            400, "Invalid site ID"
        )

    def fetch():

        # ==========================================
        # 1. MongoDB
        # ==========================================

        site = mongo_db.sites.find_one({
            "_id": site_id
        })

        if not site:

            raise HTTPException(
                404, "Site not found"
            )

        city = mongo_db.cities.find_one({
            "_id": site["city_id"]
        })

        try:

            # ======================================
            # 2. Neo4j
            # ======================================

            with neo4j_driver.session() as session:

                graph = session.run(
                    """
                    MATCH (s:Site {id: $site_id})

                    OPTIONAL MATCH
                        (s)-[:NEAR]-(nearby:Site)

                    WITH s,
                         collect(DISTINCT nearby.id)
                         AS nearby_ids

                    OPTIONAL MATCH
                        (s)-[:COVERS]-(g:Guide)

                    RETURN nearby_ids,
                           collect(DISTINCT g.id)
                           AS guide_ids
                    """,

                    site_id=site_id

                ).single()

            if graph is None:

                raise ValueError(
                    "Site missing from Neo4j"
                )

            nearby_ids = graph["nearby_ids"]

            guide_ids = graph["guide_ids"]

            nearby_sites = list(
                mongo_db.sites.find({
                    "_id": {
                        "$in": nearby_ids
                    }
                })
            )

            guides = list(
                mongo_db.providers.find(
                    {
                        "_id": {
                            "$in": guide_ids
                        },
                        "type": "guide"
                    },
                    {
                        "_id": 1,
                        "name": 1,
                        "name_en": 1,
                        "name_ar": 1,
                        "description_en": 1,
                        "description_ar": 1,
                        "languages": 1,
                        "city_id": 1
                    }
                )
            )


            # ======================================
            # 3. InfluxDB
            # ======================================

            visits_query = f'''
                from(bucket: "{INFLUXDB_BUCKET}")
                  |> range(start: -365d)

                  |> filter(fn: (r) =>
                      r._measurement == "tourism_activity"
                      and r._field == "count"
                      and r.event_type =~ /visit/
                      and r.site_id == "{site_id}"
                  )

                  |> group()
                  |> sum()
                  |> yield(name: "site_visits")
            '''

            ratings_query = f'''
                from(bucket: "{INFLUXDB_BUCKET}")
                  |> range(start: -365d)

                  |> filter(fn: (r) =>
                      r._measurement == "tourism_activity"
                      and r._field == "rating"
                      and r.target_type == "site"
                      and r.target_id == "{site_id}"
                  )

                  |> group()
                  |> mean()
                  |> yield(name: "site_rating")
            '''

            query_api = influx_client.query_api()

            visits_tables = query_api.query(
                query=visits_query,
                org=INFLUXDB_ORG
            )

            rating_tables = query_api.query(
                query=ratings_query,
                org=INFLUXDB_ORG
            )

            total_visits = sum(
                int(record.get_value() or 0)

                for table in visits_tables

                for record in table.records
            )

            rating_values = [

                float(record.get_value())

                for table in rating_tables

                for record in table.records

                if record.get_value() is not None
            ]

            average_rating = (
                round(rating_values[0], 2)
                if rating_values
                else None
            )


            # ======================================
            # 4. Pinecone
            # ======================================

            from backend.routers.search import get_model

            def as_text(value):

                if isinstance(value, dict):

                    return " ".join(
                        str(item)
                        for item in value.values()
                    )

                return str(value or "")

            search_text = " ".join([

                as_text(site.get("name_en")),

                as_text(site.get("name_ar")),

                as_text(site.get("name")),

                as_text(site.get("description_en")),

                as_text(site.get("description_ar")),

                as_text(site.get("description"))

            ]).strip()

            vector = get_model().encode(
                search_text,
                normalize_embeddings=True
            ).tolist()

            results = pinecone_index.query(

                namespace="heritage-sites",

                vector=vector,

                top_k=6,

                include_metadata=True
            )

            similar_sites = []

            for match in results.matches:

                if match.id == site_id:

                    continue

                related_site = mongo_db.sites.find_one({
                    "_id": match.id
                })

                if related_site:

                    similar_sites.append({

                        "site": related_site,

                        "similarity": round(
                            float(match.score), 4
                        )

                    })

                if len(similar_sites) == 5:

                    break

        except Exception:

            logger.exception(
                "Integrated site lookup failed"
            )

            raise HTTPException(
                503,
                "Integrated data source unavailable"
            )


        # ==========================================
        # Combined Response
        # ==========================================

        top_reviews = list(mongo_db.reviews.find(
            {"target_type": "site", "target_id": site_id},
            {"_id": 0, "rating": 1, "comment": 1}
        ).sort([("rating", -1), ("created_at", -1)]).limit(5))

        return {

            "site": site,

            "city": city,

            "nearby_sites": nearby_sites,

            "guides": guides,

            "statistics": {

                "period_days": 365,

                "total_visits": total_visits,

                "average_rating": average_rating

            },

            "similar_sites": similar_sites,
            "top_reviews": top_reviews,

            "data_sources": [

                "MongoDB",

                "Neo4j",

                "InfluxDB",

                "Pinecone"

            ]

        }


    # ==============================================
    # 5. Redis Cache
    # ==============================================

    return get_cached_data(

        f"api:v1:site:{site_id}:details",

        fetch,

        response

    )
