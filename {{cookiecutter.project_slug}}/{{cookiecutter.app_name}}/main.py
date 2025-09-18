from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from {{cookiecutter.app_name}}.api.v1 import api_router
from {{cookiecutter.app_name}}.core.config import settings
from {{cookiecutter.app_name}}.core.logging import setup_logging

# from {{cookiecutter.app_name}}.core.database import connect_to_mongo, close_mongo_connection

# Setup logging
setup_logging()

app = FastAPI(
    title="{{cookiecutter.project_name}}",
    description="{{cookiecutter.description}}",
    version="{{cookiecutter.version}}",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(api_router, prefix="/api/v1")

# Add future API versions here
# from {{cookiecutter.app_name}}.api.v2 import api_router as api_v2_router
# app.include_router(api_v2_router, prefix="/api/v2")


@app.get("/")
async def root() -> dict[str, str]:
    return {"message": "Welcome to {{cookiecutter.project_name}}"}


# Database lifecycle events (uncomment based on your database choice)
# @app.on_event("startup")
# async def startup_db_client():
#     """Connect to database on startup"""
#     await connect_to_mongo()
#
#
# @app.on_event("shutdown")
# async def shutdown_db_client():
#     """Close database connection on shutdown"""
#     await close_mongo_connection()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("{{cookiecutter.app_name}}.main:app", host="0.0.0.0", port=8000, reload=True)
