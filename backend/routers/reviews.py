from uuid import uuid5, NAMESPACE_URL
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from pymongo.errors import DuplicateKeyError

from backend.database.connections import (
    mongo_db,
    neo4j_driver
)

from backend.routers.auth import require_roles
from backend.routers.bookings import (
    transaction, enqueue, now
)

router = APIRouter(tags=["Reviews & Recommendations"])
db = mongo_db


class ReviewCreate(BaseModel):

    booking_id: str
    target_type: Literal["site", "guide", "guesthouse"]
    target_id: str
    rating: int = Field(ge=1, le=5)
    comment: str = Field(min_length=3, max_length=1000)


# 1. Create Review

@router.post("/reviews", status_code=201)
def create_review(
    data: ReviewCreate,
    user: dict = Depends(require_roles("visitor"))
):

    def operation(session):

        booking = db.bookings.find_one({
            "_id": data.booking_id,
            "visitor_id": user["_id"]
        }, session=session)

        if not booking:
            raise HTTPException(404, "Booking not found")

        if booking["status"] != "completed":
            raise HTTPException(
                409, "Booking must be completed"
            )

        allowed = False

        if booking["type"] == "tour":

            tour = db.tours.find_one({
                "_id": booking["target_id"]
            }, session=session)

            if tour:

                if data.target_type == "site":
                    allowed = data.target_id in tour.get(
                        "site_ids", []
                    )

                elif data.target_type == "guide":
                    allowed = (
                        data.target_id == tour["guide_id"]
                    )

        elif booking["type"] == "stay":

            allowed = (
                data.target_type == "guesthouse"
                and data.target_id == booking["target_id"]
            )

        if not allowed:
            raise HTTPException(403, "Invalid review target")

        query = {
            "booking_id": data.booking_id,
            "target_id": data.target_id,
            "target_type": data.target_type
        }

        if db.reviews.find_one(query, session=session):
            raise HTTPException(409, "Review already exists")

        review_id = "R" + uuid5(
            NAMESPACE_URL,
            f'{data.booking_id}:{data.target_type}:{data.target_id}'
        ).hex

        review = {
            "_id": review_id,
            "visitor_id": user["_id"],
            **data.model_dump(),
            "created_at": now()
        }

        db.reviews.insert_one(review, session=session)

        enqueue("review_created", review, session)

        return review

    try:
        return transaction(operation)

    except DuplicateKeyError:
        raise HTTPException(409, "Review already exists")


# 2. Get Reviews

@router.get("/reviews")
def get_reviews(
    target_id: str | None = None,
    target_type: str | None = None
):

    query = {}

    if target_id:
        query["target_id"] = target_id

    if target_type:
        query["target_type"] = target_type

    reviews = list(
        db.reviews.find(query).sort("created_at", -1)
    )

    average = (
        round(
            sum(r["rating"] for r in reviews) / len(reviews),
            2
        )
        if reviews else 0
    )

    return {
        "total": len(reviews),
        "average_rating": average,
        "reviews": reviews
    }


# 3. Graph Recommendations

@router.get("/recommendations")
def recommendations(
    interest_id: str | None = None,
    user: dict = Depends(require_roles("visitor"))
):

    interests = user.get("interest_ids") or user.get(
        "interests", []
    )

    if interest_id:
        interests = [interest_id]

    visited = db.visits.distinct(
        "site_id",
        {"visitor_id": user["_id"]}
    )

    query = """
    MATCH (s:Site)

    WHERE NOT s.id IN $visited

    OPTIONAL MATCH (s)-[:RELATED_TO]-(i:Interest)

    WHERE i.id IN $interests
       OR EXISTS {
           MATCH (:Visitor {id: $visitor_id})
                 -[:INTERESTED_IN]->(i)
       }

    WITH s, count(DISTINCT i) AS interest_matches

    OPTIONAL MATCH (other:Visitor)-[:VISITED]->(s),
                   (other)-[:INTERESTED_IN]->(shared:Interest)
    WHERE other.id <> $visitor_id AND shared.id IN $interests

    WITH s, interest_matches, count(DISTINCT other) AS similar_visitors

    OPTIONAL MATCH (v:Visitor)-[:VISITED]->(s)

    RETURN s.id AS site_id,
           interest_matches,
           similar_visitors,
           count(DISTINCT v) AS popularity

    ORDER BY similar_visitors DESC,
             interest_matches DESC,
             popularity DESC,
             site_id ASC

    LIMIT 5
    """

    with neo4j_driver.session() as session:

        results = session.run(
            query,
            visited=visited,
            interests=interests,
            visitor_id=user["_id"]
        ).data()

    recommendations = []

    for result in results:

        site = db.sites.find_one({
            "_id": result["site_id"]
        })

        if site:
            recommendations.append({
                "site": site,
                "interest_matches": result["interest_matches"],
                "similar_visitors": result["similar_visitors"],
                "popularity": result["popularity"]
            })

    return {
        "source": "Neo4j + MongoDB",
        "total": len(recommendations),
        "recommendations": recommendations
    }