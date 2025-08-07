from fastapi import Header, HTTPException, status
from src.core.config import settings



async def verify_static_token(x_access_token: str = Header(...)):
    if x_access_token != settings.access_secret_key:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid token")