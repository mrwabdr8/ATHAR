
from fastapi import (
    APIRouter,
    HTTPException,
    Response,
    Depends
)

from pydantic import BaseModel, Field
from pymongo import ReturnDocument
from redis.exceptions import RedisError

from backend.database.connections import (
    mongo_db,
    redis_client
)

from backend.routers.heritage import get_cached_data
from backend.routers.auth import require_roles


router = APIRouter(tags=["Providers & Tours"])

db = mongo_db


# Public Provider Fields

PUBLIC_FIELDS = {
    "_id": 1,
    "name": 1,
    "name_en": 1,
    "name_ar": 1,
    "type": 1,
    "city_id": 1,
    "description": 1,
    "description_en": 1,
    "description_ar": 1,
    "services": 1,
    "services_en": 1,
    "services_ar": 1,
    "languages": 1,
    "covered_sites": 1,
    "site_ids": 1,
    "photos": 1,
    "gallery": 1,
    "price_per_night": 1,
    "total_rooms": 1,
    "capacity": 1
}


# Profile Schema

class ProviderUpdate(BaseModel):

    description_en: str | None = Field(
        default=None,
        max_length=2000
    )

    description_ar: str | None = Field(
        default=None,
        max_length=2000
    )

    services_en: list[str] | None = Field(
        default=None,
        max_length=20
    )

    services_ar: list[str] | None = Field(
        default=None,
        max_length=20
    )

    languages: list[str] | None = Field(
        default=None,
        max_length=10
    )


# 1. Get All Providers

@router.get("/providers")
def get_providers(
    response: Response,
    city_id: str | None = None,
    provider_type: str | None = None
):

    query = {}

    if city_id:
        query["city_id"] = city_id

    if provider_type:
        query["type"] = provider_type

    def fetch():

        providers = list(
            db.providers.find(query, PUBLIC_FIELDS)
        )

        return {
            "total": len(providers),
            "providers": providers
        }

    return get_cached_data(
        f"api:v1:providers:{city_id}:{provider_type}",
        fetch,
        response
    )


# 2. Get Provider Details

@router.get("/providers/{provider_id}")
def get_provider(provider_id: str):

    provider = db.providers.find_one(
        {"_id": provider_id},
        PUBLIC_FIELDS
    )

    if not provider:

        raise HTTPException(
            404, "Provider not found"
        )

    city = db.cities.find_one({
        "_id": provider["city_id"]
    })

    reviews = list(
        db.reviews.find({
            "target_id": provider_id,
            "target_type": provider["type"]
        }).sort("created_at", -1)
    )

    rating = (
        round(
            sum(r["rating"] for r in reviews)
            / len(reviews),
            2
        )
        if reviews else None
    )

    site_ids = provider.get(
        "covered_sites",
        provider.get("site_ids", [])
    )

    sites = list(
        db.sites.find({
            "_id": {"$in": site_ids}
        })
    )

    tours = []

    if provider["type"] == "guide":

        tours = list(
            db.tours.find({
                "guide_id": provider_id
            })
        )

    return {
        "provider": provider,
        "city": city,
        "covered_sites": sites,
        "tours": tours,
        "average_rating": rating,
        "total_reviews": len(reviews),
        "reviews": reviews
    }


# 3. Update Provider Profile

@router.patch("/providers/{provider_id}")
def update_provider(
    provider_id: str,
    data: ProviderUpdate,
    user: dict = Depends(
        require_roles(
            "admin",
            "guide",
            "guesthouse_provider"
        )
    )
):

    provider = db.providers.find_one({
        "_id": provider_id
    })

    if not provider:

        raise HTTPException(
            404, "Provider not found"
        )

    if user["role"] != "admin":

        owner = provider.get(
            "owner_user_id",
            provider.get("user_id")
        )

        expected_type = (
            "guide"
            if user["role"] == "guide"
            else "guesthouse"
        )

        if (
            owner != user["_id"]
            or provider["type"] != expected_type
        ):

            raise HTTPException(
                403, "Access denied"
            )

    updates = data.model_dump(
        exclude_none=True
    )

    if not updates:

        return get_provider(provider_id)

    result = db.providers.find_one_and_update(
        {"_id": provider_id},
        {"$set": updates},
        projection=PUBLIC_FIELDS,
        return_document=ReturnDocument.AFTER
    )

    try:

        for key in redis_client.scan_iter(
            "api:v1:providers:*"
        ):

            redis_client.delete(key)

    except RedisError:

        pass

    return result


# 4. Get Guides

@router.get("/guides")
def get_guides():

    guides = list(
        db.providers.find(
            {"type": "guide"},
            PUBLIC_FIELDS
        )
    )

    return {
        "total": len(guides),
        "guides": guides
    }


# 5. Get Guesthouses

@router.get("/guesthouses")
def get_guesthouses():

    guesthouses = list(
        db.providers.find(
            {"type": "guesthouse"},
            PUBLIC_FIELDS
        )
    )

    return {
        "total": len(guesthouses),
        "guesthouses": guesthouses
    }


# 6. Get Tours

@router.get("/tours")
def get_tours(
    response: Response,
    guide_id: str | None = None
):

    query = {}

    if guide_id:
        query["guide_id"] = guide_id

    def fetch():

        tours = list(
            db.tours.find(query)
        )

        return {
            "total": len(tours),
            "tours": tours
        }

    return get_cached_data(
        f"api:v1:tours:{guide_id}",
        fetch,
        response
    )


# 7. Get Tour Details

@router.get("/tours/{tour_id}")
def get_tour(tour_id: str):

    tour = db.tours.find_one({
        "_id": tour_id
    })

    if not tour:

        raise HTTPException(
            404, "Tour not found"
        )

    return tour


# 8. Guesthouse Availability

@router.get("/guesthouses/{guesthouse_id}/availability")
def get_availability(guesthouse_id: str):

    inventory = list(
        db.stay_inventory.find({
            "guesthouse_id": guesthouse_id
        }).sort("date", 1)
    )

    return {
        "guesthouse_id": guesthouse_id,
        "availability": inventory
    }
