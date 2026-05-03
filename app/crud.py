"""Database access layer for Link entities."""

from sqlalchemy.orm import Session

from app.models import Link
from app.utils import generate_slug

_MAX_SLUG_ATTEMPTS = 10


def _slug_exists(db: Session, slug: str) -> bool:
    """Return True if the slug is already taken."""
    return db.query(Link).filter(Link.slug == slug).first() is not None


def create_link(db: Session, original_url: str) -> Link:
    """Persist a new Link with a unique random slug.

    Retries slug generation on collision up to ``_MAX_SLUG_ATTEMPTS`` times.
    Raises ``RuntimeError`` if a free slug cannot be produced.
    """
    for _ in range(_MAX_SLUG_ATTEMPTS):
        slug = generate_slug()
        if not _slug_exists(db, slug):
            link = Link(slug=slug, original_url=original_url)
            db.add(link)
            db.commit()
            db.refresh(link)
            return link
    raise RuntimeError("Could not generate a unique slug after several attempts.")


def get_link_by_slug(db: Session, slug: str) -> Link | None:
    """Return the Link with the given slug, or None if it does not exist."""
    return db.query(Link).filter(Link.slug == slug).first()


def list_links(db: Session, skip: int = 0, limit: int = 100) -> list[Link]:
    """Return a paginated list of links ordered by creation time descending."""
    return (
        db.query(Link)
        .order_by(Link.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


def increment_clicks(db: Session, link: Link) -> Link:
    """Increment the click counter for the given link and persist it."""
    link.clicks += 1
    db.commit()
    db.refresh(link)
    return link


def delete_link(db: Session, link: Link) -> None:
    """Remove the link from the database."""
    db.delete(link)
    db.commit()
