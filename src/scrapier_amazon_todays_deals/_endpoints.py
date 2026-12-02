"""The one endpoint this package wraps: ``amazon-todays-deals``.

It is cursor paginated: the cursor locks the input and every filter in.

``ITEMS_KEY`` is the envelope key holding the rows, taken from a live
response rather than from a schema.
"""
from __future__ import annotations

from typing import NamedTuple, Tuple

__all__ = [
    "Endpoint",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "TERMINAL_JOB_STATUSES",
]


class Endpoint(NamedTuple):
    """Where to send, what to read back, and how long the server allows."""

    slug: str
    items_key: str
    timeout_sec: int
    paginated: bool


#: ``amazon-todays-deals`` - Amazon Today's Deals.
ENDPOINT = Endpoint(
    slug="amazon-todays-deals",
    items_key="deals",
    timeout_sec=45,
    paginated=True,
)

#: Convenience aliases.
SLUG = ENDPOINT.slug
ITEMS_KEY = ENDPOINT.items_key

#: Statuses a v1 job never leaves.
TERMINAL_JOB_STATUSES = frozenset({"completed", "failed", "partial"})

# This endpoint has no Celery task behind it, so it has no bulk-job form
# and this package exposes no bulk() method.
