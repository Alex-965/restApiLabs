from typing import Optional

from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jwt.exceptions import InvalidTokenError

from core.security import read_token

_bearer = HTTPBearer(auto_error=False)


def try_auth(
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(_bearer),
) -> Optional[dict]:
    if credentials is None:
        return None
    try:
        payload = read_token(credentials.credentials)
        if payload.get("kind") != "access":
            return None
        return {"id": payload["uid"], "username": payload["username"]}
    except InvalidTokenError:
        return None


def require_auth(
    current_user: Optional[dict] = Depends(try_auth),
) -> dict:
    if current_user is None:
        raise HTTPException(status_code=401, detail="Authorization required")
    return current_user
