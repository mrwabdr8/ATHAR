from redis.exceptions import RedisError
from fastapi import HTTPException

from backend.database.connections import redis_client
from backend.utils.security import ACCESS_TOKEN_EXPIRE_MINUTES

SESSION_TTL = ACCESS_TOKEN_EXPIRE_MINUTES * 60


# 1. Create Session

def create_session(session_id, user_id):

    try:

        redis_client.setex(
            f"auth:session:{session_id}",
            SESSION_TTL,
            user_id
        )

    except RedisError:

        raise HTTPException(
            status_code=503,
            detail="Session service unavailable"
        )


# 2. Validate Session

def validate_session(session_id, user_id):

    try:

        stored_user = redis_client.get(
            f"auth:session:{session_id}"
        )

        return stored_user == user_id

    except RedisError:

        raise HTTPException(
            status_code=503,
            detail="Session service unavailable"
        )


# 3. Delete Session

def delete_session(session_id):

    try:

        redis_client.delete(
            f"auth:session:{session_id}"
        )

    except RedisError:

        raise HTTPException(
            status_code=503,
            detail="Session service unavailable"
        )