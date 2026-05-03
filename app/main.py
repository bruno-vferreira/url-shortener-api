"""FastAPI application entry point."""

from fastapi import FastAPI

from app.database import Base, engine
from app.routers import health, links, redirect

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="URL Shortener API",
    description="A minimal URL shortener built with FastAPI and SQLAlchemy.",
    version="0.1.0",
)

# Order matters: the catch-all `/{slug}` route in `redirect` must be
# registered LAST, otherwise it would intercept paths like `/links` or
# `/stats/{slug}`.
app.include_router(health.router)
app.include_router(links.router)
app.include_router(redirect.router)
