from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def health_check() -> dict[str, str]:
    """Health check endpoint"""
    return {"status": "healthy", "service": "{{cookiecutter.project_name}}"}


@router.get("/ready")
async def readiness_check() -> dict[str, str]:
    """Readiness check endpoint"""
    # Add your readiness checks here (database connectivity, etc.)
    return {"status": "ready"}


@router.get("/live")
async def liveness_check() -> dict[str, str]:
    """Liveness check endpoint"""
    return {"status": "alive"}
