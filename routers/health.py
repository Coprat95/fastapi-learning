from fastapi import APIRouter

# APIRouter groups related endpoints into a separate module.
# This keeps main.py clean and makes it easy to add more routers later.
router = APIRouter(tags=["health"])

# The @router.get decorator registers a handler for HTTP GET requests
# at the given path. FastAPI automatically converts the returned dict to JSON.
@router.get("/health")
def health_check():
    return {"status": "ok", "version": "0.1.0"}
