"""Official Python client for the Scrapier ``amazon-todays-deals`` endpoint.

Scrape Amazon Today's Deals, with the savings and deal state on each
row.

Walks Amazon's Today's Deals page, with the discount broken out: what
you pay, what it was, the saving in both money and percent, and the
state of the deal.

::

    from scrapier_amazon_todays_deals import AmazonTodaysDeals

    client = AmazonTodaysDeals(api_key="sk_live_...")   # or $SCRAPIER_API_KEY

    deals = client.todays_deals("United States", max_items=100)
    for deal in deals:
        print(deal["title"], deal["price_to_pay"],
              deal["savings_percentage_value"], deal["deal_state"])

This endpoint has no bulk-job form on the server, so there is no
``bulk()`` method here.

:class:`AsyncAmazonTodaysDeals` is the same surface, awaited.

One package per endpoint: this one wraps ``amazon-todays-deals`` and
nothing else. See the README for the other Scrapier endpoint packages.

Create a key at https://app.scrapier.io/dashboard/api-keys.
"""
from ._endpoints import ENDPOINT, ITEMS_KEY, SLUG
from ._http import DEFAULT_BASE_URL, ENV_API_KEY, ENV_BASE_URL
from ._version import __version__
from .async_client import AsyncAmazonTodaysDeals
from .client import AmazonTodaysDeals
from .errors import (
    APIError,
    AuthenticationError,
    BadRequestError,
    ConfigurationError,
    InsufficientCreditsError,
    JobFailedError,
    NotFoundError,
    RateLimitError,
    ScrapeTimeoutError,
    ScrapierError,
    ServerError,
    ServiceUnavailableError,
    TransportError,
)
from .models import Page

__all__ = [
    "__version__",
    "AmazonTodaysDeals",
    "AsyncAmazonTodaysDeals",
    "Page",
    "ScrapierError",
    "ConfigurationError",
    "TransportError",
    "APIError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditsError",
    "NotFoundError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ScrapeTimeoutError",
    "ServerError",
    "JobFailedError",
    "DEFAULT_BASE_URL",
    "ENV_API_KEY",
    "ENV_BASE_URL",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
]
