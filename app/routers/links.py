"""Link management endpoints: create, list, stats, delete."""

from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas import LinkCreate, LinkListItem, LinkOut, LinkStats

router = APIRouter(tags=["links"])


def _build_short_url(request: Request, slug: str) -> str:
    """Build the absolute short URL using the incoming request base."""
    base = str(request.base_url).rstrip("/")
    return f"{base}/{slug}"


@router.post(
    "/shorten",
    response_model=LinkOut,
    status_code=status.HTTP_201_CREATED,
)
def shorten_url(payload: LinkCreate, request: Request, db: Session = Depends(get_db)) -> LinkOut:
    """Create a new shortened link from the provided URL."""
    try:
        link = crud.create_link(db, original_url=str(payload.url))
    except RuntimeError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(exc),
        ) from exc
    return LinkOut(
        slug=link.slug,
        short_url=_build_short_url(request, link.slug),
        original_url=link.original_url,
    )


@router.get("/links", response_model=list[LinkListItem])
def list_links(
    skip: int = Query(0, ge=0, description="Number of records to skip."),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return."),
    db: Session = Depends(get_db),
) -> list[LinkListItem]:
    """Return a paginated list of all stored links."""
    return crud.list_links(db, skip=skip, limit=limit)


@router.get("/stats/{slug}", response_model=LinkStats)
def get_link_stats(slug: str, db: Session = Depends(get_db)) -> LinkStats:
    """Return statistics for the given slug, or 404 if it does not exist."""
    link = crud.get_link_by_slug(db, slug)
    if link is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Slug not found.")
    return link


@router.delete("/links/{slug}", status_code=status.HTTP_204_NO_CONTENT)
def delete_link(slug: str, db: Session = Depends(get_db)) -> None:
    """Delete the link identified by ``slug``. Returns 404 if it does not exist."""
    link = crud.get_link_by_slug(db, slug)
    if link is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Slug not found.")
    crud.delete_link(db, link)
