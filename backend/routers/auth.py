
import jwt

from uuid import uuid4
from datetime import datetime, timezone
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import (
    OAuth2PasswordBearer,
    OAuth2PasswordRequestForm
)

from pydantic import BaseModel, Field
from pymongo import ReturnDocument
from pymongo.write_concern import WriteConcern

from backend.database.connections import (
    mongo_db,
    mongo_client
)

from backend.schemas.user import (
    UserRegister,
    UserResponse,
    Token
)

from backend.services.auth_service import (
    register_user,
    authenticate_user,
    public_user
)

from backend.utils.security import (
    create_access_token,
    decode_access_token
)

from backend.services.session_service import (
    create_session,
    validate_session,
    delete_session
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


# 1. Profile Schema

class ProfileUpdate(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    interest_ids: list[str] | None = Field(
        default=None,
        max_length=20
    )

    preferred_languages: list[
        Literal[
            "Arabic",
            "English",
            "French",
            "Spanish",
            "German"
        ]
    ] | None = Field(
        default=None,
        max_length=5
    )


# 2. Register

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
def register(data: UserRegister):

    return register_user(data)


# 3. Login

@router.post("/login", response_model=Token)
def login(
    form: OAuth2PasswordRequestForm = Depends()
):

    user = authenticate_user(
        form.username,
        form.password
    )

    token = create_access_token(user["_id"])

    payload = decode_access_token(token)

    create_session(
        payload["jti"],
        user["_id"]
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


# 4. Verify Current User

def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    error = HTTPException(
        status_code=401,
        detail="Invalid or expired session",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:

        payload = decode_access_token(token)

        user_id = payload["sub"]
        session_id = payload["jti"]

    except jwt.InvalidTokenError:

        raise error

    if not validate_session(session_id, user_id):

        raise error

    user = mongo_db.users.find_one({
        "_id": user_id
    })

    if not user:

        raise error

    return user


# 5. Role-Based Access Control

def require_roles(*allowed_roles):

    def check_role(
        user: dict = Depends(get_current_user)
    ):

        if user.get("role") not in allowed_roles:

            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )

        return user

    return check_role


# 6. Current User

@router.get("/me", response_model=UserResponse)
def get_profile(
    user: dict = Depends(get_current_user)
):

    return public_user(user)


# 7. Available Interests

@router.get("/interests")
def get_interests():

    interests = list(
        mongo_db.interests.find().sort("_id", 1)
    )

    return {
        "total": len(interests),
        "interests": interests
    }


# 8. Visitor Profile

def visitor_profile(user):

    return {
        **public_user(user),

        "interest_ids": user.get(
            "interest_ids",
            user.get("interests", [])
        ),

        "preferred_languages": user.get(
            "preferred_languages",
            user.get("languages", [])
        )
    }


@router.get("/profile")
def get_visitor_profile(
    user: dict = Depends(
        require_roles("visitor")
    )
):

    return visitor_profile(user)


# 9. Update Profile and Create Sync Task

@router.patch("/profile")
def update_profile(
    data: ProfileUpdate,
    user: dict = Depends(
        require_roles("visitor")
    )
):

    updates = {}

    if data.name is not None:

        name = data.name.strip()

        if len(name) < 2:

            raise HTTPException(
                400, "Invalid name"
            )

        updates["name"] = name

    if data.interest_ids is not None:

        interests = list(
            dict.fromkeys(data.interest_ids)
        )

        valid = mongo_db.interests.count_documents({
            "_id": {"$in": interests}
        })

        if valid != len(interests):

            raise HTTPException(
                400, "Invalid interest ID"
            )

        updates["interest_ids"] = interests
        updates["interests"] = interests

    if data.preferred_languages is not None:

        languages = list(
            dict.fromkeys(
                data.preferred_languages
            )
        )

        updates["preferred_languages"] = languages
        updates["languages"] = languages

    if not updates:

        return visitor_profile(user)

    task_id = uuid4().hex

    # MongoDB Transaction

    def operation(session):

        updated_user = mongo_db.users.find_one_and_update(
            {"_id": user["_id"]},
            {"$set": updates},
            return_document=ReturnDocument.AFTER,
            session=session
        )

        if not updated_user:

            raise HTTPException(
                404, "User not found"
            )

        # Transactional Outbox

        mongo_db.sync_tasks.insert_one({

            "_id": task_id,

            "kind": "profile_updated",

            "payload": {
                "user_id": user["_id"]
            },

            "status": "pending",

            "attempts": 0,

            "created_at": datetime.now(
                timezone.utc
            )

        }, session=session)

        return updated_user

    with mongo_client.start_session() as session:

        updated_user = session.with_transaction(
            operation,
            write_concern=WriteConcern("majority")
        )

    return {
        **visitor_profile(updated_user),
        "graph_sync": "pending"
    }


# 10. Logout

@router.post("/logout")
def logout(
    token: str = Depends(oauth2_scheme),
    user: dict = Depends(get_current_user)
):

    payload = decode_access_token(token)

    delete_session(payload["jti"])

    return {
        "message": "Logged out successfully"
    }


# 11. Visitor Access Test

@router.get("/visitor-test")
def visitor_test(
    user: dict = Depends(
        require_roles("visitor")
    )
):

    return {
        "message": "Visitor access granted",
        "role": user["role"]
    }


# 12. Admin Access Test

@router.get("/admin-test")
def admin_test(
    user: dict = Depends(
        require_roles("admin")
    )
):

    return {
        "message": "Admin access granted",
        "role": user["role"]
    }
