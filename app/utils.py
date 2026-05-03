"""Utility helpers."""

import secrets
import string

SLUG_LENGTH = 6
_SLUG_ALPHABET = string.ascii_letters + string.digits


def generate_slug(length: int = SLUG_LENGTH) -> str:
    """Generate a cryptographically secure random alphanumeric slug.

    Uses ``secrets.choice`` so the generated value is suitable for
    public-facing identifiers and resistant to prediction.
    """
    return "".join(secrets.choice(_SLUG_ALPHABET) for _ in range(length))
