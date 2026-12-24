# Input and output fields of the Hotwire Hotel Scraper

The names are the same as in the Actor on Apify.

## Input

| Field | Type | Default | Description |
|---|---|---|---|
| `search` | string | required | City, area, airport or landmark, as you would type it into Hotwire's search box, e.g. Las Vegas, Orlando or Times Square. |
| `maxItems` | integer | `100` | Maximum number of properties to scrape. |
| `checkIn` | string | – | Check-in date, YYYY-MM-DD. Leave both dates empty to search a 1-night stay 7 days from today. |
| `checkOut` | string | – | Check-out date, YYYY-MM-DD, later than the check-in date (at most 28 nights). |
| `rooms` | integer | `1` | Number of rooms to book. Adults and children are spread evenly over the rooms. From 1 to 8. |
| `adults` | integer | `2` | Number of adults, at least one per room. |
| `childrenAges` | array | – | One age (0–17) per child, e.g. [4, 9] for two children. Leave empty for no children. |
| `sortBy` | string | `recommended` | Order of the results, as on Hotwire's search page. One of `recommended`, `price_low_to_high`, `price_high_to_low`, `star_rating`, `savings`. |
| `minPrice` | integer | – | Lowest average nightly price in USD, as on Hotwire's price slider. |
| `maxPrice` | integer | – | Highest average nightly price in USD. Hotwire's slider ends at $1,000+, which is used when only a minimum is set. |
| `starRating` | array | – | Only properties with any of these star ratings (half stars round down, e.g. 3.5 counts as 3). Any of `1`, `2`, `3`, `4`, `5`. |
| `minGuestRating` | string | `any` | Only properties with at least this guest review score (out of 10). One of `any`, `7`, `8`, `9`. |
| `rateType` | string | `all` | Hot Rate deals are Hotwire's discounted rates where the hotel's name is revealed only after booking. Choose all rates, standard rates only or Hot Rate deals only. One of `all`, `standard`, `hot_rate`. |
| `amenities` | array | – | Only properties that Hotwire lists under all of these amenities. With `free_breakfast`, some of them can still show 'Breakfast for a fee' in the output. Any of 42 values, such as `pool`, `indoor_pool`, `hot_tub`, `spa_services_onsite`. |
| `accessibility` | array | – | Only properties with all of these accessibility features. Any of `elevator`, `accessible_bathroom`, `roll_in_shower`, `in_room_accessibility`, `stair_free_path_to_entrance`, `accessible_parking`, `service_animals_allowed`, `sign_language_capable_staff`. |
| `onlyAvailable` | boolean | `false` | Hide properties that are sold out for your dates. |

## Output

`a.b` is a nested field, `a[].b` is a field of every element in a list. Long examples are shortened.
A value the site does not show is `null` or empty.

| Field | Type | Description | Example |
|---|---|---|---|
| `propertyId` | string | Hotwire property id; null for Hot Rate deals, where the hotel stays hidden until booking. | `133202546` |
| `name` | string | Hotel name, or the generic description of a Hot Rate deal (e.g. '3-star Hotel'). | `4-star Casino` |
| `url` | string | Link to the listing on Hotwire for the searched dates and guests. | `https://vacation.hotwire.com/Newark-Hotels-Belleville-Motor-…` |
| `isHotRate` | boolean | True for Hot Rate deals (hotel name revealed after booking). | `true` |
| `image` | string | Main photo URL | `https://images.trvl-media.com/lodging/1000000/50000/40800/40…` |
| `images` | array | All photo URLs of the search result | `https://images.trvl-media.com/lodging/1000000/50000/40800/40…` |
| `area` | string | Neighborhood or town | `West of Strip - Sahara Ave` |
| `distance` | number | Distance from `distanceFrom` | `2.6` |
| `distanceUnit` | string | Unit of the distance, usually `mi` | `mi` |
| `distanceFrom` | string | The place the distance is measured from | `Las Vegas` |
| `starRating` | number | Star class, 1 to 5 in half steps | `4` |
| `reviewScore` | number | Guest score out of 10 | `8.8` |
| `reviewLabel` | string | Label of the guest score | `Excellent` |
| `reviewCount` | integer | Number of guest reviews | `4602` |
| `amenities` | array | Amenities highlighted in the search results | `Parking included` |
| `pricePerNight` | number | Nightly room rate shown on the card, before taxes and fees. | `81` |
| `totalPrice` | number | Total for the whole stay and all rooms, taxes and fees included. | `286` |
| `originalTotalPrice` | number | Crossed-out total price | `368` |
| `discountPercent` | number | Discount in percent | `22.3` |
| `priceCurrency` | string | `USD`, `null` without a price | `USD` |
| `badges` | array | Deal and price labels | `Hot Rate $82 off` |
| `roomsLeft` | integer | Rooms left at this price | `6` |
| `isAvailable` | boolean | `false` if sold out; the prices are then `null` | `true` |
| `destination` | string | The place your search was matched to | `Las Vegas, Nevada, United States of America` |
| `regionId` | string | Hotwire ID of that place | `2008` |
| `checkIn` | string | Check-in date | `2027-03-12` |
| `checkOut` | string | Check-out date | `2027-03-14` |
| `nights` | integer | Length of the stay in nights | `2` |
| `rooms` | integer | Rooms searched | `1` |
| `adults` | integer | Adults searched | `2` |
| `children` | integer | Children searched | `0` |
| `scrapedAt` | string | Time of scraping, ISO 8601 UTC | `2026-12-23T22:16:33Z` |
