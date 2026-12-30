# Rightmove Scraper API

Scrape Rightmove with a JSON API. This repo has working Python examples for DataGuru's Rightmove scraper APIs: Rightmove Estate Agents, Rightmove UK Property Search and Rightmove Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Rightmove APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Rightmove Estate Agents](#rightmove-estate-agents) | Directory of estate agents and letting branches in a UK location on Rightmove. | $0.0008 | [https://dataguru.cc/apis/rightmove-agents/](https://dataguru.cc/apis/rightmove-agents/) |
| [Rightmove UK Property Search](#rightmove-uk-property-search) | Search UK properties for sale or to rent on Rightmove. | $0.0008 | [https://dataguru.cc/apis/rightmove-search/](https://dataguru.cc/apis/rightmove-search/) |
| [Rightmove Property Details](#rightmove-property-details) | Extract property details, price, tenure, council tax band, EPC rating, agent info, and floorplans on Rightmove. | $0.0008 | [https://dataguru.cc/apis/rightmove-property-details/](https://dataguru.cc/apis/rightmove-property-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/rightmove-scraper-api.git
cd rightmove-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py rightmove-agents
```

## Examples

Every example covers all 3 Rightmove APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O rightmove.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Rightmove Estate Agents

Directory of estate agents and letting branches in a UK location on Rightmove.

- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/agents`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/rightmove-agents/
- Documentation: https://dataguru.cc/documentation/rightmove-agents/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | yes | UK town or postcode, e.g. Manchester |

**Response fields:** `query`, `location_name`, `url`, `page`, `total_pages`, `total_agents`, `agents`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/rightmove/agents" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "Manchester"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "Manchester",
  "location_name": "Manchester, Greater Manchester",
  "url": "https://www.rightmove.co.uk/estate-agents/find.html?locationIdentifier=REGION%5E904&page=1",
  "page": 1,
  "total_pages": 28,
  "total_agents": 20,
  "agents": [
    {
      "branch_id": "51893",
      "agent_name": "222 Estates Ltd, Warrington",
      "company_name": "222 Estates Ltd",
      "branch_name": "Warrington",
      "url": "https://www.rightmove.co.uk/estate-agents/agent/222-Estates-Ltd/Warrington-51893.html",
      "address": "222 Orford Lane, Warrington, WA2 7BB",
      "services": [
        "Sales",
        "Lettings"
      ],
      "logo_url": "https://media.rightmove.co.uk/partner-logo/17826530-LOGO-1765966191.jpeg",
      "description": "Warrington is a thriving town with many landmarks and companies. There has been Mr Smiths, The Golden Gates, Warrington Wolves.......and Key Lettings. 2017 marks the end for what we once knew as Key Lettings. We thought this year is a chance for us to freshen things up a little, offer the same great service we always have- but with a few extra products.......and a new name of course!We are an…",
      "contact_url": "https://www.rightmove.co.uk/estate-agents/contactBranch.html?branchId=51893&backListLink={backQueryParam}"
    },
    {
      "branch_id": "279053",
      "agent_name": "A To Bee Property, Bury",
      "company_name": "A To Bee Property",
      "branch_name": "Bury",
      "url": "https://www.rightmove.co.uk/estate-agents/agent/A-To-Bee-Property/Bury-279053.html",
      "address": "24 Mountbatten Close, Unsworth, Bury, BL9 8PU",
      "services": [
        "Sales",
        "Lettings"
      ],
      "logo_url": "https://media.rightmove.co.uk/partner-logo/33868574-LOGO-1765968059.png",
      "description": "A To Bee Property is an independent estate agent based in Bury, run by directors Andy Burns and Kieran Anderson. We sell homes across Bury, Whitefield, Prestwich, Radcliffe and wider Greater Manchester. Andy does every valuation himself, so you deal with someone who knows your home from the first visit. We're members of The Property Ombudsman, and client money is protected through Propertymark…",
      "contact_url": "https://www.rightmove.co.uk/estate-agents/contactBranch.html?branchId=279053&backListLink={backQueryParam}"
    },
    {
      "branch_id": "103879",
      "agent_name": "A Wilson Estates, Stalybridge",
      "company_name": "A Wilson Estates",
      "branch_name": "Stalybridge",
      "url": "https://www.rightmove.co.uk/estate-agents/agent/A-Wilson-Estates/Stalybridge-103879.html",
      "address": "122 Mottram Road, Stalybridge, SK15 2QU",
      "services": [
        "Sales",
        "Lettings"
      ],
      "logo_url": "https://media.rightmove.co.uk/partner-logo/13895212-LOGO-1765971536.jpeg",
      "description": "Welcome to A Wilson EstatesA Wilson Estates is a positive and friendly Independent Estate Agency for Residential Sales, Lettings & Property Management in Stalybridge and surrounding areas.Fully committed to provide a quality service which achieves results time after time..We recognise how difficult and demanding moving home can be and as such our aim is to provide you with a service that ensures…",
      "contact_url": "https://www.rightmove.co.uk/estate-agents/contactBranch.html?branchId=103879&backListLink={backQueryParam}"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Rightmove Estate Agents",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Rightmove UK Property Search

Search UK properties for sale or to rent on Rightmove.

- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/rightmove-search/
- Documentation: https://dataguru.cc/documentation/rightmove-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `channel` | string | no | Channel: buy or rent Default: `buy`. |
| `location` | string | yes | UK town, postcode, or region, e.g. Manchester, London |
| `page` | integer | no | Results page number Default: `1`. |

**Response fields:** `query`, `url`, `listing_type`, `total_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/rightmove/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "Manchester"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "Manchester",
  "url": "https://www.rightmove.co.uk/property-for-sale/find.html?locationIdentifier=REGION%5E904&index=0",
  "listing_type": "sale",
  "total_results": 6484,
  "results": [
    {
      "property_id": "96241650",
      "url": "https://www.rightmove.co.uk/properties/96241650#/?channel=RES_BUY",
      "price": {
        "amount": 249950,
        "currency": "GBP",
        "display_price": "£249,950",
        "price_qualifier": "Offers in Region of"
      },
      "bedrooms": 1,
      "bathrooms": 1,
      "property_type": "1 bedroom apartment for sale",
      "address": "West One, Manchester M50",
      "summary": "1-bedroom apartment close to Salford Quays with high projected NET yields.",
      "main_image": "https://media.rightmove.co.uk:443/dir/crop/10:9-16:9/property-photo/db7c0ca2e/96241650/db7c0ca2e2ce90bf0e70f928e79682e1_max_476x317.jpeg",
      "agent": {
        "branch_name": "RW Invest, Manchester",
        "display_address": "/estate-agents/agent/RW-Invest/Manchester-79755.html"
      },
      "added_or_reduced": "new on 2026-12-08T10:57:13Z"
    },
    {
      "property_id": "94405431",
      "url": "https://www.rightmove.co.uk/properties/94405431#/?channel=RES_BUY",
      "price": {
        "amount": 3500000,
        "currency": "GBP",
        "display_price": "£3,500,000",
        "price_qualifier": "Guide Price"
      },
      "bedrooms": 3,
      "bathrooms": 2,
      "property_type": "3 bedroom penthouse for sale",
      "address": "Great Bridgewater Street, Manchester",
      "summary": "***A rare opportunity to acquire one of Manchester's most significant luxury homes.\n***",
      "main_image": "https://media.rightmove.co.uk:443/dir/crop/10:9-16:9/property-photo/f0df498af/94405431/f0df498af54aa93ae9fc46fd0c87a10e_max_476x317.png",
      "agent": {
        "branch_name": "TK Property Group Ltd, Covering Manchester",
        "display_address": "/estate-agents/agent/TK-Property-Group-Ltd/Covering-Manchester-269975.html"
      },
      "added_or_reduced": "new on 2026-10-16T15:50:09Z"
    },
    {
      "property_id": "174820148",
      "url": "https://www.rightmove.co.uk/properties/174820148#/?channel=RES_BUY",
      "price": {
        "amount": 3500000,
        "currency": "GBP",
        "display_price": "£3,500,000",
        "price_qualifier": "Guide Price"
      },
      "bedrooms": 3,
      "bathrooms": 4,
      "property_type": "3 bedroom penthouse for sale",
      "address": "Viadux, Albion Street, Manchester, Greater Manchester, M1",
      "summary": "Discover this exceptional penthouse at Viadux, one of Manchester’s most prestigious residential developments that merges industrial heritage with a striking contemporary design.",
      "main_image": "https://media.rightmove.co.uk:443/dir/crop/10:9-16:9/property-photo/0adb135bd/174820148/0adb135bda6e15161c8869d8255c648a_max_476x317.jpeg",
      "agent": {
        "branch_name": "Savills New Homes, New Homes North West",
        "display_address": "/estate-agents/agent/Savills-New-Homes/New-Homes-North-West-17805.html"
      },
      "added_or_reduced": "new on 2026-04-23T09:48:08Z"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Rightmove UK Property Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Rightmove Property Details

Extract property details, price, tenure, council tax band, EPC rating, agent info, and floorplans on Rightmove.

- Endpoint: `POST https://api.dataguru.cc/api/v1/rightmove/property-details`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/rightmove-property-details/
- Documentation: https://dataguru.cc/documentation/rightmove-property-details/

The examples find the `target` with [Rightmove UK Property Search](#rightmove-uk-property-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `target` | string | yes | Rightmove property URL or property ID |

**Response fields:** `target`, `url`, `property_id`, `title`, `property_type`, `description`, `key_features`, `address`, `pricing`, `specs`, `images`, `floorplans`, `nearest_stations`, `agent`, `virtual_tours`, `epc_graphs`, `listing_history`, `neighbourhood`, `regional_property`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/rightmove/property-details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "target": "https://www.rightmove.co.uk/properties/93328365#/?channel=RES_BUY",
  "url": "https://www.rightmove.co.uk/properties/93328365#/?channel=RES_BUY",
  "property_id": "93328365",
  "title": "5 bedroom penthouse",
  "property_type": "Penthouse",
  "description": "*Over 5500 SQFT of internal space!* Outstanding penthouse apartment in the iconic Axis Tower development.\nDescriptionSavills are proud to present this exceptional penthouse apartment within the iconic Axis Tower development.Extending to approximately 5,555 sq ft, this remarkable residence is among the largest apartments in Manchester city centre, offering an exceptional level of living and…",
  "address": {
    "display_address": "Axis Tower, 9 Whitworth Street West, Manchester, Greater Manchester, M1",
    "outcode": "M1",
    "incode": "5JB",
    "uk_country": "England",
    "latitude": 53.474345,
    "longitude": -2.248392
  },
  "pricing": {
    "amount": 3250000.0,
    "currency": "GBP",
    "display_price": "£3,250,000",
    "price_qualifier": "Guide Price",
    "price_per_sqft": 585.06
  },
  "specs": {
    "bedrooms": 5,
    "bathrooms": 5,
    "key_features": [
      "Exceptional views of the city centre skyline",
      "Right to park for three parking spaces",
      "On-site concierge",
      "High spec/finish throughout",
      "Over 5500 sqft of living space"
    ]
  },
  "key_features": [
    "Exceptional views of the city centre skyline",
    "Right to park for three parking spaces",
    "On-site concierge",
    "High spec/finish throughout",
    "Over 5500 sqft of living space"
  ],
  "images": [
    {
      "url": "https://media.rightmove.co.uk/property-photo/adf0bdffc/93328365/adf0bdffcfb8ec75817eb47d31d69a22.jpeg",
      "caption": "External"
    },
    {
      "url": "https://media.rightmove.co.uk/property-photo/a0e5afee2/93328365/a0e5afee2c290b7e8f29f5efdc78f602.jpeg",
      "caption": "Living Area"
    },
    {
      "url": "https://media.rightmove.co.uk/property-photo/b0951d072/93328365/b0951d0723176807a0ca0f6af327a40a.jpeg",
      "caption": "Living Area"
    }
  ],
  "floorplans": [
    {
      "url": "https://media.rightmove.co.uk/property-floorplan/698b5c861/93328365/698b5c861cfe3e223a103cfd90a59acf.jpeg",
      "caption": "Floorplan"
    }
  ],
  "virtual_tours": [],
  "epc_graphs": [
    {
      "url": "https://media.rightmove.co.uk/property-epc/e2f628ad9/93328365/e2f628ad976ebc33ec7d468fa7d9cb63.png",
      "caption": "EPC Rating Graph"
    }
  ],
  "nearest_stations": [
    {
      "name": "Deansgate Station",
      "distance_miles": 0.10069209011135608,
      "types": [
        "NATIONAL_TRAIN"
      ]
    },
    {
      "name": "Manchester Deansgate-Castlefield Tram Stop",
      "distance_miles": 0.2252823316578511,
      "types": [
        "TRAM"
      ]
    },
    {
      "name": "Manchester Oxford Road Station",
      "distance_miles": 0.25664031150417954,
      "types": [
        "NATIONAL_TRAIN"
      ]
    }
  ],
  "neighbourhood": {
    "assigned_schools": [
      {
        "name": "St Philip's Church of England Primary School",
        "distance_miles": 0.4,
        "type": "State",
        "phase": "Voluntary aided school",
        "gender": "Mixed",
        "rating": "Good",
        "rating_body": "UNKNOWN"
      },
      {
        "name": "Crown Street Primary School",
        "distance_miles": 0.34,
        "type": "State",
        "phase": "Free schools",
        "gender": "Mixed",
        "rating": "No Rating Available",
        "rating_body": "UNKNOWN"
      }
    ],
    "shopping_and_markets": [
      "Exceptional views of the city centre skyline",
      "Right to park for three parking spaces",
      "The scale of the accommodation, combined with a well-considered layout and high quality finishes, creates a home rarely available within the city centre market"
    ],
    "transport_links": [
      {
        "name": "Deansgate Station",
        "distance_miles": 0.10069209011135608,
        "types": [
          "NATIONAL_TRAIN"
        ]
      },
      {
        "name": "Manchester Deansgate-Castlefield Tram Stop",
        "distance_miles": 0.2252823316578511,
        "types": [
          "TRAM"
        ]
      }
    ]
  },
  "agent": {
    "company_name": "Savills",
    "branch_name": "Savills, Manchester",
    "phone": "+1 555-0100",
    "display_address": "50 Bridge Street, Manchester,\r\nM3 3BW"
  },
  "listing_history": "Added on 18/09/2026",
  "regional_property": {
    "tenure": "Leasehold",
    "years_remaining": 117,
    "council_tax_band": "H",
    "annual_ground_rent": 3202,
    "annual_service_charge": 29857.6
  },
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Rightmove Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
