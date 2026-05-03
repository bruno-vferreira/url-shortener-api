"""Slug redirect endpoint.

This router intentionally lives in its own module so it can be registered
LAST in ``app.main``: the catch-all ``/{slug}`` path would otherwise
swallow other routes.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db

router = APIRouter(tags=["redirect"])


@router.get("/{slug}")
def redirect_to_original(slug: str, db: Session = Depends(get_db)) -> RedirectResponse:
    """Redirect to the original URL associated with ``slug`` and bump its counter.

    Returns 302 on success and 404 when the slug is not found.
    """
    link = crud.get_link_by_slug(db, slug)
    if link is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Slug not found.")
    crud.increment_clicks(db, link)
    return RedirectResponse(url=link.original_url, status_code=status.HTTP_302_FOUND)
