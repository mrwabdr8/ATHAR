from uuid import uuid4
from datetime import datetime, timezone

from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError

from backend.database.connections import mongo_db, mongo_client
from pymongo.write_concern import WriteConcern
from backend.schemas.user import UserRegister
from backend.utils.security import (
    hash_password,
    verify_password
)


# Return public user information

def public_user(user):

    return {
        "id": user["_id"],
        "name": user["name"],
        "email": user["email"],
        "role": user["role"]
    }


# 1. Register New User

def register_user(data: UserRegister):

    email = str(data.email).lower().strip()

    existing_user = mongo_db.users.find_one({
        "email": email
    })

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    user = {
        "_id": "V" + uuid4().hex,
        "name": data.name.strip(),
        "email": email,
        "password_hash": hash_password(data.password),
        "role": "visitor",
        "interest_ids": [],
        "created_at": datetime.now(timezone.utc)
    }

    # ATHAR: registration outbox
    def operation(session):
        mongo_db.users.insert_one(user, session=session)
        mongo_db.sync_tasks.insert_one({
            "_id": uuid4().hex,
            "kind": "profile_updated",
            "payload": {"user_id": user["_id"]},
            "status": "pending",
            "attempts": 0,
            "created_at": datetime.now(timezone.utc)
        }, session=session)

    try:
        with mongo_client.start_session() as session:
            session.with_transaction(
                operation, write_concern=WriteConcern("majority")
            )

    except DuplicateKeyError:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return public_user(user)


# 2. Authenticate User

def authenticate_user(email: str, password: str):

    user = mongo_db.users.find_one({
        "email": email.lower().strip()
    })

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        password,
        user.get("password_hash")
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return user