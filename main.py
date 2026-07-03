from fastapi import FastAPI

from routers.health import router as health_router

# This is the FastAPI application instance. Uvicorn imports it as "main:app"
# and uses it to serve incoming HTTP requests.
app = FastAPI()

# include_router attaches all routes defined in the health router to the app.
# No prefix is used, so GET /health is served at the root path /health.
app.include_router(health_router)
