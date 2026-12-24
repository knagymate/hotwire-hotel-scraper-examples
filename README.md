# Hotwire Hotel Scraper: Python & JavaScript examples

Download hotel prices, Hot Rate deals and availability on Hotwire for a city, area or airport and your travel dates as JSON, CSV or Excel.

These examples use the [Hotwire Hotel Scraper](https://apify.com/knagymate/hotwire-scraper), a hosted Actor on Apify. You need a free Apify account and an API token; you don't have to host anything. The repository holds client examples only, the Actor itself runs on Apify.

> **Disclosure:** I am the author and maintainer of this Actor. This project is independent and is not affiliated with or endorsed by Hotwire.

## What you get

- Price per night without taxes and fees, and the total price of the stay with them
- Hot Rate deals marked in the data. Hotwire shows the name of these hotels only after booking, so you get a description such as `3-star Hotel`
- Crossed-out price, discount in percent and deal badges
- Rooms left and sold-out status for your dates
- Star class, guest score and number of reviews
- Area, distance from the searched place, highlighted amenities and photo links

All fields are described in [FIELDS.md](FIELDS.md). [sample/sample.csv](sample/sample.csv) has 60 real rows.

## Who it is for

- **Hotels and revenue managers:** compare your rate with other hotels in the same area for the dates that matter to you
- **Travel agencies and deal sites:** find Hot Rate offers and large discounts to publish
- **Market analysts:** follow prices and sold-out hotels around conventions, concerts and holidays

## Quick start

Set your token first. You find it in the [Apify Console](https://console.apify.com/settings/integrations).

```bash
export APIFY_TOKEN=your_token
```

### Python

Needs Python 3.10 or newer: `apify-client` 3 doesn't install on older versions, such as the Python 3.9 that comes with macOS.

```bash
cd examples
pip install -r requirements.txt
python quickstart.py
```

```python
import os
from decimal import Decimal

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "search": "New York",
    "rateType": "standard",
    "onlyAvailable": True,
    "maxItems": 20
}

# max_total_charge_usd stops the run before it can cost more than this.
run = client.actor("knagymate/hotwire-scraper").call(run_input=run_input, max_total_charge_usd=Decimal("0.50"))

for item in client.dataset(run.default_dataset_id).iterate_items():
    print(item.get("name"), item.get("starRating"), item.get("pricePerNight"), item.get("totalPrice"))

print("Dataset ID for to_csv.py:", run.default_dataset_id)
```

### JavaScript

```bash
cd examples
npm install
node quickstart.js
```

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
  search: "New York",
  rateType: "standard",
  onlyAvailable: true,
  maxItems: 20
};

// maxTotalChargeUsd stops the run before it can cost more than this.
const run = await client.actor('knagymate/hotwire-scraper').call(input, { maxTotalChargeUsd: 0.5 });

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) {
  console.log(item.name, item.starRating, item.pricePerNight, item.totalPrice);
}
```

### Save as CSV or Excel

```bash
python to_csv.py <dataset ID> results.csv
python to_csv.py <dataset ID> results.xlsx
```

## What it costs

You pay per result plus a small start fee. ~1,000 hotels ≈ $5.00 on the Free plan.

| Results | Free plan | Gold plan and above, about |
|---|---|---|
| 50 hotels | $0.25 | $0.10 |
| 1,000 hotels | $5.00 | $2.00 |
| 10,000 hotels | $50.00 | $20.00 |

Prices as of December 2026; the [Store page](https://apify.com/knagymate/hotwire-scraper) always shows the current ones. The examples stop at 50 hotels, and the quick start scripts also set a $0.50 limit per run.

## Use cases

Paste one of these inputs into the Actor's JSON input in Apify Console, or use it as the input in the scripts above. The dates are examples, so set your own.

| Use case | What it does | Input | Store |
|---|---|---|---|
| Track competitor rates | Named hotels in and around Miami Beach that still have rooms for fixed dates, without Hot Rate deals. Run it on a schedule to see how rates move. | [competitor-rates.json](examples/competitor-rates.json) | [Run it](https://apify.com/knagymate/hotwire-scraper) |
| Find 4 and 5 star Hot Rate deals | Only Hot Rate deals with 4 stars or more, lowest total price first. | [hot-rate-deals.json](examples/hot-rate-deals.json) | [Run it](https://apify.com/knagymate/hotwire-scraper) |
| Find cheap, well-rated hotels | Hotels in the Chicago area, lowest total price first, up to 120 dollars a night and with a guest score of at least 8. | [cheapest-good-hotels.json](examples/cheapest-good-hotels.json) | [Run it](https://apify.com/knagymate/hotwire-scraper) |
| Find the biggest savings | Hotels with the largest savings in dollars first, with the crossed-out price and the discount in percent. | [biggest-savings.json](examples/biggest-savings.json) | [Run it](https://apify.com/knagymate/hotwire-scraper) |
| Price a family stay | Five nights for two adults and two children, only hotels with a pool and a guest score of at least 8. | [family-stay.json](examples/family-stay.json) | [Run it](https://apify.com/knagymate/hotwire-scraper) |
| Compare airport hotels | One night for one adult near Los Angeles airport, with Hotwire's airport shuttle filter. Hotwire also lists hotels almost 50 miles away, so use `distance` to keep the near ones. | [airport-hotels.json](examples/airport-hotels.json) | [Run it](https://apify.com/knagymate/hotwire-scraper) |

## FAQ

**What can I search for?** A city, area, landmark or airport, one per run. Hotwire links and single hotel pages don't work as input. `destination` shows which place was searched.

**What are the limits?** The Actor returns up to 100 hotels by default; `maxItems` changes that. A search returns fewer if fewer hotels match. A stay can be 28 nights at most, for up to 8 rooms.

**Which dates are used if I leave them empty?** A one-night stay seven days from the day of the run.

**Why do some hotels have no name or price?** Hot Rate deals have a description instead of the name and no `propertyId`, because Hotwire names the hotel only after booking. Hotels that are sold out for your dates have no price; `onlyAvailable` leaves them out.

**Do I get a link to each hotel?** The `url` field is meant for it, but it was empty in all example runs of December 2026. For named hotels, use `name` and `propertyId` instead.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML and RSS from Apify Console or the API, or CSV and Excel with `to_csv.py`.

**How fresh is the data?** Every run reads the site when it starts, so the results show what was public at that moment. Schedule the Actor in Apify Console to keep a dataset current. The sample file is a fixed snapshot.

**Am I allowed to use the data?** The Actor returns publicly visible data. You are responsible for complying with the terms of Hotwire and with the privacy laws that apply to you.

## Related Actors by the same author

- [Hotwire Reviews Scraper](https://apify.com/knagymate/hotwire-reviews-scraper): guest reviews of Hotwire hotels.
- [Agoda Hotel Scraper](https://apify.com/knagymate/fast-agoda-scraper): hotel prices and availability on Agoda.
- [Despegar Hotel Scraper](https://apify.com/knagymate/despegar-scraper): hotel prices from Despegar and Decolar.

## License

The example code is available under the [MIT license](LICENSE). The license does not cover the sample data in `sample/` or the Apify Actor itself. Sample data is included only to show the output format.
