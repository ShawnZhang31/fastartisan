from fastapi import APIRouter

from app.core.responses import success

router = APIRouter(tags=["Health"])


@router.get("/health")
async def health():
    return success({"status": "ok"})


@router.get("/health/live")
async def live():
    return success({"status": "live"})


@router.get("/health/ready")
async def ready():
    return success({"status": "ready"})

