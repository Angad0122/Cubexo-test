from fastapi import FastAPI
from .database import Base, engine
from .auth import routes as auth_routes
from .users import routes as user_routes
from .middleware.jwt_middleware import jwt_middleware

Base.metadata.create_all(bind=engine)
app = FastAPI(title="cubexo test")

app.middleware('http')(jwt_middleware)
app.include_router(auth_routes.router)
app.include_router(user_routes.router)