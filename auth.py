import os
from fastapi import Header, HTTPException, status

API_TOKEN = os.getenv("API_TOKEN", "campus-secret-token")


def verify_token(x_token: str = Header(..., alias="X-Token")) -> str:
    if x_token != API_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Yanlış və ya etibarsız X-Token",
        )
    return x_token
