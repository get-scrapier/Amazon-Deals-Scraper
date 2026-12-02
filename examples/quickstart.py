"""Amazon Today's Deals Scraper: quickstart.

    export SCRAPIER_API_KEY=sk_live_...
    python examples/quickstart.py
"""
from scrapier_amazon_todays_deals import AmazonTodaysDeals

client = AmazonTodaysDeals()  # reads SCRAPIER_API_KEY

deals = client.todays_deals("United States", max_items=100)
for deal in deals:
    print(deal["title"], deal["price_to_pay"],
          deal["savings_percentage_value"], deal["deal_state"])
