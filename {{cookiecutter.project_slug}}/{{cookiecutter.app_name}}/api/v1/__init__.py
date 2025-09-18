from fastapi import APIRouter

from {{cookiecutter.app_name}}.api.v1 import health

api_router = APIRouter()

# Include all v1 endpoints
api_router.include_router(health.router, prefix="/health", tags=["health"])

# Add your v1 routers here
# from {{cookiecutter.app_name}}.api.v1 import users
# api_router.include_router(users.router, prefix="/users", tags=["users"])
