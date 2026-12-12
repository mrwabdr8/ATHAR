from uuid import uuid4
from datetime import datetime, timezone, date, timedelta
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from pymongo.write_concern import WriteConcern
from redis.exceptions import RedisError

from backend.database.connections import (
    mongo_client, mongo_db, redis_client
)

from backend.routers.auth import (
    get_current_user, require_roles
)

router = APIRouter(
    prefix="/bookings",
    tags=["Booking Management"]
)

db = mongo_db


# Schemas

class BookingCreate(BaseModel):
    type: Literal["tour", "stay"]
    target_id: str
    participants: int = Field(default=1, ge=1, le=100)
    rooms: int = Field(default=1, ge=1, le=20)
    guests: int = Field(default=1, ge=1)
    check_in: date | None = None
    check_out: date | None = None


class StatusUpdate(BaseModel):
    status: Literal["confirmed", "completed", "cancelled"]


# Helper Functions

def now():
    return datetime.now(timezone.utc)


def transaction(callback):
    with mongo_client.start_session() as session:
        return session.with_transaction(
            callback,
            write_concern=WriteConcern("majority")
        )


def enqueue(kind, payload, session):

    db.sync_tasks.insert_one({
        "_id": uuid4().hex,
        "kind": kind,
        "payload": payload,
        "status": "pending",
        "attempts": 0,
        "created_at": now()
    }, session=session)


def invalidate_cache():

    try:
        for key in redis_client.scan_iter("api:v1:tours:*"):
            redis_client.delete(key)

    except RedisError:
        pass


def get_price(document, *fields):

    for field in fields:
        if document.get(field) is not None:
            return float(document[field])

    raise HTTPException(409, "Price not configured")


# 1. Create Booking

@router.post("", status_code=201)
def create_booking(
    data: BookingCreate,
    user: dict = Depends(require_roles("visitor"))
):

    booking_id = "B" + uuid4().hex

    def operation(session):

        booking = {
            "_id": booking_id,
            "visitor_id": user["_id"],
            "type": data.type,
            "target_id": data.target_id,
            "status": "requested",
            "currency": "ILS",
            "created_at": now(),
            "inventory_reserved": True,
            "status_history": [{
                "status": "requested",
                "timestamp": now()
            }]
        }

        # Tour Booking

        if data.type == "tour":

            tour = db.tours.find_one(
                {"_id": data.target_id},
                session=session
            )

            if not tour:
                raise HTTPException(404, "Tour not found")

            scheduled = tour.get("scheduled_at")

            if scheduled:
                if scheduled.tzinfo is None:
                    scheduled = scheduled.replace(
                        tzinfo=timezone.utc
                    )

                if scheduled <= now():
                    raise HTTPException(409, "Tour has expired")

            price = get_price(
                tour, "price", "price_per_person"
            )

            result = db.tours.update_one(
                {
                    "_id": data.target_id,
                    "available_seats": {
                        "$gte": data.participants
                    }
                },
                {
                    "$inc": {
                        "available_seats": -data.participants
                    }
                },
                session=session
            )

            if result.modified_count != 1:
                raise HTTPException(
                    409, "Not enough available seats"
                )

            booking.update({
                "participants": data.participants,
                "provider_id": tour["guide_id"],
                "scheduled_at": tour.get("scheduled_at"),
                "total_price": round(
                    price * data.participants, 2
                )
            })

        # Guesthouse Booking

        else:

            if not data.check_in or not data.check_out:
                raise HTTPException(
                    400, "Check-in and check-out required"
                )

            nights = (data.check_out - data.check_in).days

            if nights < 1 or nights > 30:
                raise HTTPException(
                    400, "Invalid stay duration"
                )

            if data.check_in < date.today():
                raise HTTPException(
                    400, "Invalid check-in date"
                )

            guesthouse = db.providers.find_one(
                {
                    "_id": data.target_id,
                    "type": "guesthouse"
                },
                session=session
            )

            if not guesthouse:
                raise HTTPException(
                    404, "Guesthouse not found"
                )

            dates = [
                (data.check_in + timedelta(days=i)).isoformat()
                for i in range(nights)
            ]

            for day in dates:

                result = db.stay_inventory.update_one(
                    {
                        "guesthouse_id": data.target_id,
                        "date": day,
                        "available_rooms": {"$gte": data.rooms}
                    },
                    {
                        "$inc": {
                            "available_rooms": -data.rooms
                        }
                    },
                    session=session
                )

                if result.modified_count != 1:
                    raise HTTPException(
                        409, f"No rooms available on {day}"
                    )

            price = get_price(
                guesthouse, "price_per_night"
            )

            booking.update({
                "provider_id": data.target_id,
                "rooms": data.rooms,
                "guests": data.guests,
                "check_in": data.check_in.isoformat(),
                "check_out": data.check_out.isoformat(),
                "reserved_dates": dates,
                "total_price": round(
                    price * data.rooms * nights, 2
                )
            })

        db.bookings.insert_one(
            booking,
            session=session
        )

        enqueue("booking_created", booking, session)

        return booking

    booking = transaction(operation)

    invalidate_cache()

    return booking


# 2. My Bookings

@router.get("/me")
def my_bookings(
    user: dict = Depends(get_current_user)
):

    bookings = list(
        db.bookings.find({
            "visitor_id": user["_id"]
        }).sort("created_at", -1)
    )

    return {
        "total": len(bookings),
        "bookings": bookings
    }


# 3. Provider and Admin Bookings

@router.get("/manage")
def manage_bookings(
    user: dict = Depends(require_roles(
        "admin", "guide", "guesthouse_provider"
    ))
):

    query = {}

    if user["role"] != "admin":

        provider_ids = [
            p["_id"]
            for p in db.providers.find({
                "owner_user_id": user["_id"]
            })
        ]

        tour_ids = [
            t["_id"]
            for t in db.tours.find({
                "guide_id": {"$in": provider_ids}
            })
        ]

        query = {
            "$or": [
                {"provider_id": {"$in": provider_ids}},
                {
                    "type": "tour",
                    "target_id": {"$in": tour_ids}
                },
                {
                    "type": "stay",
                    "target_id": {"$in": provider_ids}
                }
            ]
        }

    bookings = list(db.bookings.find(query))

    return {
        "total": len(bookings),
        "bookings": bookings
    }


# 4. Update Booking Status

@router.patch("/{booking_id}/status")
def update_status(
    booking_id: str,
    data: StatusUpdate,
    user: dict = Depends(get_current_user)
):

    def operation(session):

        booking = db.bookings.find_one(
            {"_id": booking_id},
            session=session
        )

        if not booking:
            raise HTTPException(404, "Booking not found")

        # Check permissions

        role = user["role"]

        if role == "visitor":

            if (
                booking["visitor_id"] != user["_id"]
                or data.status != "cancelled"
            ):
                raise HTTPException(403, "Access denied")

        elif role in ["guide", "guesthouse_provider"]:

            provider = db.providers.find_one(
                {
                    "_id": booking.get("provider_id"),
                    "owner_user_id": user["_id"]
                },
                session=session
            )

            if not provider:
                raise HTTPException(403, "Access denied")

        elif role != "admin":
            raise HTTPException(403, "Access denied")

        # Validate state transition

        transitions = {
            "requested": ["confirmed", "cancelled"],
            "confirmed": ["completed", "cancelled"],
            "completed": [],
            "cancelled": []
        }

        if data.status not in transitions.get(
            booking["status"], []
        ):
            raise HTTPException(
                409, "Invalid status transition"
            )

        if not booking.get("inventory_reserved"):
            raise HTTPException(
                409, "Legacy booking requires reconciliation"
            )

        # ATHAR: service completion guard
        if data.status == "completed":
            if booking["type"] == "tour":
                tour = db.tours.find_one(
                    {"_id": booking["target_id"]}, session=session
                )
                if not tour:
                    raise HTTPException(404, "Tour not found")
                scheduled = booking.get("scheduled_at") or tour.get("scheduled_at")
                duration = tour.get("duration_minutes")
                if scheduled is None or not duration or duration <= 0:
                    raise HTTPException(409, "Tour schedule not configured")
                if scheduled.tzinfo is None:
                    scheduled = scheduled.replace(tzinfo=timezone.utc)
                if now() < scheduled + timedelta(minutes=duration):
                    raise HTTPException(409, "Tour has not ended yet")
            elif booking["type"] == "stay":
                checkout = booking.get("check_out")
                if not checkout:
                    raise HTTPException(409, "Checkout date not configured")
                if date.today() < date.fromisoformat(checkout):
                    raise HTTPException(409, "Stay has not ended yet")

        # Restore availability on cancellation

        if data.status == "cancelled":

            if booking["type"] == "tour":

                db.tours.update_one(
                    {"_id": booking["target_id"]},
                    {
                        "$inc": {
                            "available_seats":
                                booking["participants"]
                        }
                    },
                    session=session
                )

            else:

                for day in booking["reserved_dates"]:

                    db.stay_inventory.update_one(
                        {
                            "guesthouse_id": booking["target_id"],
                            "date": day
                        },
                        {
                            "$inc": {
                                "available_rooms": booking["rooms"]
                            }
                        },
                        session=session
                    )

        # Update booking

        db.bookings.update_one(
            {"_id": booking_id},
            {
                "$set": {"status": data.status},
                "$push": {
                    "status_history": {
                        "status": data.status,
                        "timestamp": now()
                    }
                }
            },
            session=session
        )

        updated = db.bookings.find_one(
            {"_id": booking_id},
            session=session
        )

        enqueue(
            "booking_" + data.status,
            updated,
            session
        )

        # Record completed tour visits

        if (
            data.status == "completed"
            and booking["type"] == "tour"
        ):

            tour = db.tours.find_one(
                {"_id": booking["target_id"]},
                session=session
            )

            if tour:

                for site_id in tour.get("site_ids", []):

                    visit = {
                        "_id": "VS" + uuid4().hex,
                        "visitor_id": booking["visitor_id"],
                        "booking_id": booking_id,
                        "site_id": site_id,
                        "visited_at": now()
                    }

                    db.visits.insert_one(
                        visit, session=session
                    )

                    enqueue(
                        "visit_completed",
                        visit,
                        session
                    )

        return updated

    result = transaction(operation)

    invalidate_cache()

    return result