[![Amazon Today's Deals Scraper API by Scrapier](assets/banner.svg)](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=amazon-deals-scraper)

# Amazon Today's Deals Scraper for Python

Scrape Amazon Today's Deals to JSON, with price, savings percentage and deal state. Built on the [Scrapier API](https://scrapier.io?utm_source=github&utm_medium=referral&utm_content=amazon-deals-scraper):
one HTTPS request, no headless browser to run, no parser to maintain.

[![tests](https://github.com/get-scrapier/Amazon-Deals-Scraper/actions/workflows/test.yml/badge.svg)](https://github.com/get-scrapier/Amazon-Deals-Scraper/actions/workflows/test.yml)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue)](pyproject.toml)
[![Get a free API key](https://img.shields.io/badge/Get_a_free_API_key-F4511E)](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=amazon-deals-scraper)

[Quickstart](#quickstart) · [Fields](#what-it-does) · [CLI](#command-line) · [FAQ](#faq)

## Quickstart

1. Get an API key from the [Scrapier dashboard](https://app.scrapier.io/dashboard/api-keys?utm_source=github&utm_medium=referral&utm_content=amazon-deals-scraper). No credit card needed to start.
2. Install:

   ```bash
   pip install git+https://github.com/get-scrapier/Amazon-Deals-Scraper
   ```

3. Run:

```python
from scrapier_amazon_todays_deals import AmazonTodaysDeals

client = AmazonTodaysDeals(api_key="sk_live_...")   # or set SCRAPIER_API_KEY

deals = client.todays_deals("United States", max_items=100)
for deal in deals:
    print(deal["title"], deal["price_to_pay"],
          deal["savings_percentage_value"], deal["deal_state"])
```

The same code is in [`examples/quickstart.py`](examples/quickstart.py).

## Use cases

- **Deal alerts**
- **Price tracking**
- **Affiliate content**
- **Market research**

## What it does

Walks Amazon's Today's Deals page, with the discount broken out: what
you pay, what it was, the saving in both money and percent, and the
state of the deal.

Wraps the Scrapier `amazon-todays-deals` endpoint.

## Three ways to call

```python
# 1. A list. For scripts and one-liners.
rows = client.todays_deals(location, max_items=100)

# 2. A generator. Streams, so you can stop early and stop paying.
for row in client.iter_todays_deals(location):
    handle(row)

# 3. A page at a time. You hold the cursor, so you can resume later.
page = client.todays_deals_page(location)
save(page.items)
while page.has_more:
    page = client.todays_deals_page(cursor=page.next_cursor)
    save(page.items)
```

A `Page` carries the rows plus the envelope:

```python
page.items          # the rows
page.next_cursor    # opaque string, or None
page.has_more       # bool
page.raw_responses  # upstream payloads, when raw_data=True
page.data           # the whole envelope
len(page)           # number of rows
```

## Fields you actually get back

Observed on live responses, not copied from a schema.

| Field | Notes |
|---|---|
| `asin`, `link` | identity |
| `title` | the product name |
| `price_to_pay`, `basis_price` | what you pay and what it was |
| `savings_amount`, `savings_percentage_value` | the discount, both ways |
| `currency` | the marketplace's currency |
| `deal_type`, `deal_state` | what kind of deal, and whether it is live |
| `rating`, `reviews_count` | ratings |
| `image` | image |

## Quirks worth knowing

**This endpoint has no bulk-job form** -- it has no Celery task behind
it on the server, so there is no ``bulk()`` method here unlike the rest
of the Amazon packages.

The input is the marketplace itself rather than a URL, because the deals
page is per-country.

``deal_state`` is worth checking: a row can describe a deal that has
already ended.

## Controlling what you spend

Each page is a billable request, so bound a broad walk:

```python
client.todays_deals(location, max_items=200)   # stop after 200 rows
client.todays_deals(location, max_pages=5)     # stop after 5 requests
```

`max_items` truncates mid-page rather than buying another page to fill a
quota. Checking your balance is free:

```python
print(client.credits())
print(client.account())
```

## Async

`AsyncAmazonTodaysDeals` exposes every method `AmazonTodaysDeals` does,
with identical arguments.

```python
import asyncio
from scrapier_amazon_todays_deals import AsyncAmazonTodaysDeals

async def main():
    async with AsyncAmazonTodaysDeals() as client:
        rows = await client.todays_deals(location)

asyncio.run(main())
```

## No bulk form

This endpoint has no job form on the server, so there is no `bulk()`
method. Page through with `max_items` instead.

## Errors

Everything derives from `ScrapierError`, so one `except` can catch the
lot while you still get to be specific when it matters.

```python
from scrapier_amazon_todays_deals import InsufficientCreditsError, RateLimitError, ScrapierError

try:
    rows = client.todays_deals(location)
except InsufficientCreditsError as exc:
    print(f"out of credits: {exc.balance} left, {exc.required} needed")
except RateLimitError as exc:
    print(f"slow down for {exc.retry_after}s")
except ScrapierError as exc:
    print(f"something else: {exc}")
```

| Exception | When |
|---|---|
| `ConfigurationError` | no API key, or a reserved parameter was passed |
| `TransportError` | the request never got a response |
| `BadRequestError` | 400 — bad input |
| `AuthenticationError` | 401 — bad or missing key |
| `InsufficientCreditsError` | 402 with a balance — carries `.balance` and `.required` |
| `NotFoundError` | 404 |
| `RateLimitError` | 429 — carries `.retry_after` |
| `ScrapeTimeoutError` | 504 — the scrape itself ran out of time |
| `ServiceUnavailableError` | 503 |
| `ServerError` | 5xx |
| `JobFailedError` | a bulk job finished in `failed` — carries `.errors` |
| `APIError` | the base for anything with a status code |

429, 503, 5xx and transport failures are retried automatically with
jittered backoff that honours `Retry-After`. 400, 401, 404 and a 402
about your balance are not — retrying those only wastes time.

## Command line

```bash
export SCRAPIER_API_KEY=sk_live_...

scrapier-amazon-todays-deals <location> --max-items 50 --jsonl
```

JSON on stdout and nothing else, so it pipes. Global flags (`--api-key`,
`--base-url`, `--timeout`, `--jsonl`, `--indent`) work anywhere on the
line. Exit codes: `0` success, `2` usage or configuration, `3` API
error.

## Client reference

```python
AmazonTodaysDeals(
    api_key=None,        # falls back to $SCRAPIER_API_KEY
    base_url=None,       # falls back to $SCRAPIER_BASE_URL, then the default
    timeout=120.0,
    max_retries=3,       # for 429/503/5xx and transport failures
    http_client=None,    # bring your own httpx.Client
)
```

The key is sent in the `X-API-Key` header only — never in a URL or a
request body, so it will not end up in a proxy log.

Every call also accepts `method="GET"` if you would rather the
parameters went in the query string, `use_proxy=True` to route the
scrape through Scrapier's proxy pool, and `raw_data=True` to get the
upstream payloads instead of parsed rows.

Python 3.9+. The only dependency is `httpx`. Ships `py.typed`.

## FAQ

### Is this Amazon Today's Deals Scraper free?
The client code is MIT-licensed. It needs a Scrapier API key, and requests are
billed in credits; failed requests are not billed. See
[pricing](https://scrapier.io/pricing?utm_source=github&utm_medium=referral&utm_content=amazon-deals-scraper). You can start without a credit card.

### Do I need proxies or a headless browser?
No. The scrape runs on Scrapier's servers and returns JSON.

### How do I scrape in bulk?
This endpoint has no bulk form. Loop over your inputs, or use the async client.

### Can an AI agent use this?
Yes. See [`AGENTS.md`](AGENTS.md), or connect the
[Scrapier MCP server](https://docs.scrapier.io/ai/mcp/?utm_source=github&utm_medium=referral&utm_content=amazon-deals-scraper).

## More from Scrapier

180+ endpoints across 35+ platforms: [browse them all](https://github.com/get-scrapier).

## Support

[Open an issue](https://github.com/get-scrapier/Amazon-Deals-Scraper/issues) or read the [docs](https://docs.scrapier.io/?utm_source=github&utm_medium=referral&utm_content=amazon-deals-scraper).

## License

MIT. See [LICENSE](LICENSE).
