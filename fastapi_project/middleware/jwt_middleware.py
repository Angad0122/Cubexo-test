from fastapi import Request, HTTPException, status
from jose import JWTError, jwt
from ..config import SECRET_KEY, ALGORITHM


async def jwt_middleware(request: Request, call_next):
    if request.url.path.startswith(("/auth", "/docs", "/openapi")):
        return await call_next(request)
    
    token = request.headers.get("Authorization")
    if not token or not token.startswith("Bearer "):
        raise HTTPException(status_code=401,detail="missing or invalid token")
    token = token.split(" ")[1]
    try:
        jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        raise HTTPException(status_code=401,detail="invalid or expired token")
    return await call_next(request)