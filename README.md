# Rightmove Scraper API

Scrape Rightmove with a JSON API. This repo has working Python examples for DataGuru's Rightmove scraper APIs: Rightmove Estate Agents, Rightmove UK Property Search and Rightmove Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Rightmove APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Rightmove Estate Agents](#rightmove-estate-agents) | Directory of estate agents and letting branches in a UK location on Rightmove. | $0.0012 | [https://dataguru.cc/apis/rightmove-agents/](https://dataguru.cc/apis/rightmove-agents/) |
| [Rightmove UK Property Search](#rightmove-uk-property-search) | Search UK properties for sale or to rent on Rightmove. | $0.0012 | [https://dataguru.cc/apis/rightmove-search/](https://dataguru.cc/apis/rightmove-search/) |
| [Rightmove Property Details](#rightmove-property-details) | Extract property details, price, tenure, council tax band, EPC rating, agent info, and floorplans on Rightmove. | $0.0022 | [https://dataguru.cc/apis/rightmove-property-details/](https://dataguru.cc/apis/rightmove-property-details/) |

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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "query": "string",
  "location_name": "string",
  "url": "https://example.com/...",
  "page": 0,
  "total_pages": 0,
  "total_agents": 0,
  "agents": [
    {
      "branch_id": "1234567890",
      "agent_name": "string",
      "company_name": "string",
      "branch_name": "string",
      "url": "https://example.com/...",
      "address": "string",
      "services": [
        "string"
      ],
      "logo_url": "https://example.com/...",
      "description": "string",
      "contact_url": "https://example.com/..."
    }
  ],
  "error": "string",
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "query": "string",
  "url": "https://example.com/...",
  "listing_type": "sale",
  "total_results": 0,
  "results": [
    {
      "property_id": "1234567890",
      "url": "https://example.com/...",
      "price": {
        "amount": 0.0,
        "currency": "USD",
        "display_price": "string",
        "price_qualifier": "string"
      },
      "bedrooms": 0,
      "bathrooms": 0,
      "property_type": "string",
      "address": "string",
      "summary": "string",
      "main_image": "string",
      "agent": {
        "branch_name": "string",
        "display_address": "string"
      },
      "added_or_reduced": "string"
    }
  ],
  "error": "string",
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
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "target": "string",
  "url": "https://example.com/...",
  "property_id": "1234567890",
  "title": "string",
  "property_type": "string",
  "description": "string",
  "key_features": [
    "string"
  ],
  "address": {
    "display_address": "string",
    "outcode": "string",
    "incode": "string",
    "uk_country": "string",
    "latitude": 0.0,
    "longitude": 0.0
  },
  "pricing": {
    "amount": 0.0,
    "currency": "GBP",
    "display_price": "string",
    "price_qualifier": "string",
    "price_per_sqft": 0.0
  },
  "specs": {
    "bedrooms": 0,
    "bathrooms": 0,
    "key_features": [
      "string"
    ]
  },
  "images": [
    {
      "url": "https://example.com/...",
      "caption": "string"
    }
  ],
  "floorplans": [
    {
      "url": "https://example.com/...",
      "caption": "string"
    }
  ],
  "nearest_stations": [
    {
      "name": "string",
      "distance_miles": 0.0,
      "types": [
        "string"
      ]
    }
  ],
  "agent": {
    "company_name": "string",
    "branch_name": "string",
    "phone": "string",
    "display_address": "string"
  },
  "virtual_tours": [
    {
      "url": "https://example.com/...",
      "caption": "string"
    }
  ],
  "epc_graphs": [
    {
      "url": "https://example.com/...",
      "caption": "string"
    }
  ],
  "listing_history": "string",
  "neighbourhood": {
    "assigned_schools": [
      {
        "name": "string",
        "distance_miles": 0.0,
        "type": "string",
        "phase": "string",
        "gender": "string",
        "rating": "string",
        "rating_body": "string"
      }
    ],
    "shopping_and_markets": [
      "string"
    ],
    "transport_links": [
      {
        "name": "string",
        "distance_miles": 0.0,
        "types": [
          "string"
        ]
      }
    ]
  },
  "regional_property": {
    "tenure": "string",
    "years_remaining": 0,
    "council_tax_band": "string",
    "annual_ground_rent": 0.0,
    "annual_service_charge": 0.0
  },
  "error": "string",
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
