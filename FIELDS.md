# Output fields of the Hotwire Hotel Scraper

Generated from the dataset schema of the Actor. `a.b` is a nested field, `a[].b` is a field of every element in a list. Long examples are shortened.

| Field | Type | Description | Example |
|---|---|---|---|
| `propertyId` | string | Hotwire property id; null for Hot Rate deals, where the hotel stays hidden until booking. | `133202546` |
| `name` | string | Hotel name, or the generic description of a Hot Rate deal (e.g. '3-star Hotel'). | `4-star Casino` |
| `url` | string | Link to the listing on Hotwire; empty in all example runs of December 2026. |  |
| `isHotRate` | boolean | True for Hot Rate deals (hotel name revealed after booking). | `true` |
| `image` | string |  | `https://images.trvl-media.com/lodging/1000000/50000/40800/40…` |
| `images` | array |  | `https://images.trvl-media.com/lodging/1000000/50000/40800/40…` |
| `area` | string |  | `West of Strip - Sahara Ave` |
| `distance` | number |  | `2.6` |
| `distanceUnit` | string |  | `mi` |
| `distanceFrom` | string |  | `Las Vegas` |
| `starRating` | number |  | `4` |
| `reviewScore` | number |  | `8.8` |
| `reviewLabel` | string |  | `Excellent` |
| `reviewCount` | integer |  | `4602` |
| `amenities` | array |  | `Parking included` |
| `pricePerNight` | number | Nightly room rate shown on the card, before taxes and fees. | `81` |
| `totalPrice` | number | Total for the whole stay and all rooms, taxes and fees included. | `286` |
| `originalTotalPrice` | number |  | `368` |
| `discountPercent` | number |  | `22.3` |
| `priceCurrency` | string |  | `USD` |
| `badges` | array |  | `Hot Rate $82 off` |
| `roomsLeft` | integer |  | `6` |
| `isAvailable` | boolean |  | `true` |
| `destination` | string |  | `Las Vegas, Nevada, United States of America` |
| `regionId` | string |  | `2008` |
| `checkIn` | string |  | `2027-03-12` |
| `checkOut` | string |  | `2027-03-14` |
| `nights` | integer |  | `2` |
| `rooms` | integer |  | `1` |
| `adults` | integer |  | `2` |
| `children` | integer |  | `0` |
| `scrapedAt` | string |  | `2026-12-23T22:16:33Z` |
