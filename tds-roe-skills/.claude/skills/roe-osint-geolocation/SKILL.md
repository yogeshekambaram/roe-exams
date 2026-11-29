---
name: roe-osint-geolocation
description: Geolocate a single Street View / photo image to within ~100 m for TDS ROE OSINT questions, returning "Place, Country, Latitude, Longitude". Use when given an image and asked where it was taken.
---

# OSINT geolocation

The answer is all-or-nothing: place + country + a pin within 100 m. Narrow down from country to the exact street corner, and never submit a coordinate you haven't checked.

## Step 1: Extract clues (write them as a table)
Look at the image carefully, zooming into regions. Record:
- **Text:** shop names, street signs, phone numbers (country code, area code), URLs, licence plates (format, colour)
- **Language and script:** diacritics narrow the language
- **Road:** driving side, centre/edge line colours, bollards, kerb paint, sign shapes and colours
- **Infrastructure:** utility poles, street lamps, fire hydrants, post boxes
- **Environment:** vegetation, soil colour, terrain, sun direction (tells you the hemisphere)
- **Architecture:** building style, roof type, window bars, fences
- **Camera:** Google car generation, visible car parts (some countries have known "car meta")

## Step 2: Hypothesise
Rank the 3 most likely countries, then regions, with the clues for and against each.

## Step 3: Search
- Search for any unique text (business name + town) with WebSearch. A shop name plus a phone area code often gives the exact address.
- Suggest the user run reverse image search (Google Lens, Yandex Images, Bing Visual) on the image and on crops of distinctive buildings. You cannot do this directly, so ask them to paste the results.
- Use OpenStreetMap / Overpass queries for combinations (e.g. a church next to a fuel station on a road junction) when text is missing.

## Step 4: Confirm
- Have the user open Google Maps Street View at the candidate spot and match ≥3 fixed features (building edge, pole, sign) from the same viewing angle.
- Take coordinates from the confirmed camera position (Maps URL `@lat,lng`), rounded to 5–6 decimals.

## Output
```
Place, Country, Latitude, Longitude
```
- Use the full country name ("United States", not "USA").
- Place = town/city (or a well-known landmark if the question implies it).
- Include a confidence rating. If confidence is below "street confirmed", say what the user still needs to check before pressing Check.
