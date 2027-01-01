"""Which hotel is behind a Hotwire Hot Rate deal? Compare it with the named hotels of the same search.

A Hot Rate card hides the hotel's name, but shows its stars, guest score and review count. The named
listing of the same hotel shows them too. Some Hot Rate cards round the review count up.

    pip install "apify-client>=3"
    export APIFY_TOKEN=...          # from https://console.apify.com/account/integrations
    python identify_hot_rates.py
"""
import os
from decimal import Decimal


def rounded_up(count):
    step = 100 if count < 1000 else 500 if count < 10000 else 1000
    return (count // step + 1) * step


def candidates(deal, hotels):
    """The named hotels that show the same stars, guest score and (rounded) review count as the deal."""
    return [h for h in hotels
            if h["reviewCount"] is not None
            and (h["starRating"], h["reviewScore"]) == (deal["starRating"], deal["reviewScore"])
            and deal["reviewCount"] in (h["reviewCount"], rounded_up(h["reviewCount"]))]


def report(items):
    hotels = [i for i in items if not i["isHotRate"]]
    deals = [i for i in items if i["isHotRate"]]
    for deal in deals:
        found = candidates(deal, hotels)
        if len(found) == 1 and found[0]["totalPrice"]:
            hotel = found[0]
            saving = 100 * (1 - deal["totalPrice"] / hotel["totalPrice"])
            print(f"${deal['totalPrice']:.0f} {deal['name']} in {deal['area']} -> probably {hotel['name']}, "
                  f"open price ${hotel['totalPrice']:.0f} ({saving:.0f}% less)")
        else:
            print(f"${deal['totalPrice']:.0f} {deal['name']} in {deal['area']} -> {len(found)} candidates, not sure")


if __name__ == "__main__":
    from apify_client import ApifyClient

    client = ApifyClient(os.environ["APIFY_TOKEN"])
    run_input = {
        "search": "Las Vegas",
        "checkIn": "2027-03-10",    # an example, use future dates
        "checkOut": "2027-03-12",
        "starRating": ["4"],        # 4 and 4.5 stars
        "rateType": "all",          # hidden and named rates in one search
        "maxItems": 100,
    }
    # The run stops before it can cost more than 1 dollar.
    run = client.actor("knagymate/hotwire-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("1.00"))
    report(list(client.dataset(run.default_dataset_id).iterate_items()))

# You are responsible for following Hotwire's terms and the laws that apply to you.
