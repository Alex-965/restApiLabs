import uuid
from typing import Optional

from jwt.exceptions import InvalidTokenError
from sqlalchemy.ext.asyncio import AsyncSession

from core.security import (
    make_hash, check_hash,
    gen_access_token, gen_refresh_token, read_token,
)
from repository import user_repository
from schemas.user import SignupForm

_token_store: set[str] = set()


async def signup(db: AsyncSession, data: SignupForm) -> Optional[object]:
    if await user_repository.get_by_username(db, data.username):
        return None
    return await user_repository.create(db, {
        "id": str(uuid.uuid4()),
        "username": data.username,
        "hashed_password": make_hash(data.password),
        "is_active": True,
    })


async def signin(db: AsyncSession, username: str, password: str) -> Optional[dict]:
    user = await user_repository.get_by_username(db, username)
    if not user or not check_hash(password, user.hashed_password) or not user.is_active:
        return None
    access = gen_access_token(user.id, user.username)
    refresh = gen_refresh_token(user.id)
    _token_store.add(refresh)
    return {"access_token": access, "refresh_token": refresh, "token_type": "bearer"}


async def renew(db: AsyncSession, token: str) -> Optional[dict]:
    if token not in _token_store:
        return None
    try:
        payload = read_token(token)
        if payload.get("kind") != "refresh":
            return None
        user_id = payload["uid"]
    except InvalidTokenError:
        _token_store.discard(token)
        return None

    user = await user_repository.get_by_id(db, user_id)
    if not user or not user.is_active:
        _token_store.discard(token)
        return None

    _token_store.discard(token)
    new_access = gen_access_token(user.id, user.username)
    new_refresh = gen_refresh_token(user.id)
    _token_store.add(new_refresh)
    return {"access_token": new_access, "refresh_token": new_refresh, "token_type": "bearer"}


def revoke(token: str) -> None:
    _token_store.discard(token)


def flush_tokens() -> None:
    _token_store.clear()
