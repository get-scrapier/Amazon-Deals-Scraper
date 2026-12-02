# Changelog

All notable changes to `scrapier-amazon-todays-deals` are recorded here.
This project follows [Semantic
Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-10-28

First release. Wraps the `amazon-todays-deals` endpoint.

### Added

- `AmazonTodaysDeals` and `AsyncAmazonTodaysDeals`, with identical surfaces.
- `todays_deals`, `iter_todays_deals` and `todays_deals_page`, bounded by `max_items` and `max_pages`, with a repeated-cursor guard so a server that re-serves a cursor cannot bill an endless loop.
- No `bulk()` method: this endpoint has no job form on the server.
- A typed error hierarchy under `ScrapierError`, including `InsufficientCreditsError` carrying `.balance` and `.required`, and `RateLimitError` carrying `.retry_after`. 429/503/5xx and transport failures retry with jittered backoff; 400/401/404 and a 402 about the balance do not.
- `scrapier-amazon-todays-deals` command-line tool, JSON-only on stdout.
- `fetch()` as an escape hatch for parameters not yet wrapped.
- `py.typed`, so type checkers see the annotations.

### Renamed parameters

The wire name is kept in `_params.py` and nowhere else:

- `location` for the wire's `location_name`.

### Notes on the API

Measured against the live endpoint and documented in the README rather
than smoothed over:

- **This endpoint has no bulk-job form** -- it has no Celery task behind
it on the server, so there is no ``bulk()`` method here unlike the rest
of the Amazon packages.

- The input is the marketplace itself rather than a URL, because the
deals page is per-country.

- ``deal_state`` is worth checking: a row can describe a deal that has
already ended.

[0.1.0]: https://github.com/devscraper-007/scrapier-amazon-todays-deals/releases/tag/v0.1.0
