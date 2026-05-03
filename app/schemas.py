"""Pydantic V2 request/response schemas."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class LinkCreate(BaseModel):
    """Payload to create a shortened link."""

    url: HttpUrl = Field(
        ...,
        description="The original URL to shorten.",
        json_schema_extra={"example": "https://www.example.com/some/long/path"},
    )


class LinkOut(BaseModel):
    """Response returned after a link is created."""

    model_config = ConfigDict(from_attributes=True)

    slug: str = Field(..., json_schema_extra={"example": "aB3xZ9"})
    short_url: str = Field(..., json_schema_extra={"example": "http://localhost:8000/aB3xZ9"})
    original_url: str = Field(
        ...,
        json_schema_extra={"example": "https://www.example.com/some/long/path"},
    )


class LinkStats(BaseModel):
    """Statistics for a shortened link."""

    model_config = ConfigDict(from_attributes=True)

    slug: str = Field(..., json_schema_extra={"example": "aB3xZ9"})
    original_url: str = Field(
        ...,
        json_schema_extra={"example": "https://www.example.com/some/long/path"},
    )
    clicks: int = Field(..., json_schema_extra={"example": 42})
    created_at: datetime = Field(..., json_schema_extra={"example": "2026-05-03T12:00:00Z"})


class LinkListItem(BaseModel):
    """A single link entry in the paginated list response."""

    model_config = ConfigDict(from_attributes=True)

    slug: str
    original_url: str
    clicks: int
    created_at: datetime
