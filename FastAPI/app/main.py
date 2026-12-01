
from fastapi import FastAPI

from app.routers import courses


app = FastAPI(
    title="Engineering Journey API",
    description="Backend learning project",
    version="1.0.0"
)


app.include_router(courses.router)
