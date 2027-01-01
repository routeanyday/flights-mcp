# Flights MCP — Free Flight Search MCP Server & REST API

**Free real-time flight search MCP server & REST API for AI agents and developers.** Query live one-way, round-trip, and multi-city/open-jaw fares across **1,000+ legacy airlines and budget carriers** (Ryanair, VietJet, AirAsia, Wizz, Kiwi meta-search) with specific `flight_number` lookup, flexible-date price calendars, exact carry-on/checked bag weights, layover timelines, price insights, and verified booking links — **no API key or credit card required**.

- **Hosted Remote MCP (Streamable HTTP):** `https://routeanyday.com/mcp`
- **REST API (OpenAPI 3.1):** `https://routeanyday.com/v1/openapi.json`
- **Agent Setup (`llms.txt`):** `https://routeanyday.com/llms.txt`
- **Live Web Search & Docs:** [routeanyday.com](https://routeanyday.com) · [Flight MCP Guide](https://routeanyday.com/guides/flight-mcp-server) · [Free Flight API Guide](https://routeanyday.com/guides/free-flight-search-api)
- **Full Travel Suite (Flights + Hotels + Airbnb + Tours + Restaurants + eSIM):** [routeanyday/travel](https://github.com/routeanyday/travel)

---

## Why Flights MCP (RouteAnyDay)?

- **Zero setup, hosted remote MCP:** Connect directly to `https://routeanyday.com/mcp` — no local Docker, Node, or Python server to run or maintain.
- **Live fares + budget carriers:** Combines major legacy airlines with low-cost carriers (`deep_search: true` unlocks deeper LCC & mixed-carrier combos).
- **Real baggage & timelines:** Returns exact carry-on / checked bag counts and kg weights, layover airports and durations, and interactive MCP App timeline cards in supported hosts.
- **Generous free tier:** **30 live searches/day** with no signup, or **120/day (1,500/month)** with a free Google or GitHub API key at [routeanyday.com/account](https://routeanyday.com/account) (or 1-click bot Device Flow via `POST /v1/auth/device`). Commercial prepaid packs start at $12 one-time for 10,000 non-expiring credits ($1.20/1k, excluding applicable tax).

---

## Quick Connect (MCP)

### Claude Code

```bash
claude mcp add --transport http routeanyday-flights https://routeanyday.com/mcp
```

### Cursor (1-Click Install)

[![Add to Cursor](https://img.shields.io/badge/Cursor-Add%20Flights%20MCP-09090b?style=for-the-badge)](cursor://anysphere.cursor-deeplink/mcp/install?name=routeanyday-flights&config=eyJ1cmwiOiJodHRwczovL3JvdXRlYW55ZGF5LmNvbS9tY3AifQ==)

Or add to `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "routeanyday-flights": {
      "url": "https://routeanyday.com/mcp"
    }
  }
}
```

### VS Code / GitHub Copilot (1-Click Install)

[![Install in VS Code](https://img.shields.io/badge/VS%20Code-Install%20Flights%20MCP-007ACC?style=for-the-badge)](vscode:mcp/install?%7B%22name%22%3A%22routeanyday-flights%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Frouteanyday.com%2Fmcp%22%7D)

### Claude Desktop / Claude.ai / Windsurf / Cline / Goose / Codex

Add a remote **Streamable HTTP** MCP server pointing to:

```text
https://routeanyday.com/mcp
```

### Universal Agent Skill (`skills.sh`)

```bash
npx skills add routeanyday/travel
```

### ChatGPT / Custom GPT Actions

Import the OpenAPI 3.1 spec directly:

```text
https://routeanyday.com/v1/openapi.json
```

---

## Flight Search Tools & Parameters

| Tool | What it does |
|---|---|
| `search_places` | Resolve city names, airports, multi-airport metro codes (`LON`, `NYC`, `TYO`, `BKK`), and coordinates |
| `search_flights` | Search live one-way, round-trip, or multi-city/open-jaw (`segments`) fares across 1,000+ airlines & LCCs (including specific `flight_number` lookup) with stops, baggage kg, duration, price insights, and booking URLs |
| `search_cheapest_dates` | Scan daily lowest one-way or round-trip fares across a flexible window (up to 62 days) with `low`/`typical`/`high` price ratings and booking URLs |
| `get_offer_details` | Inspect full fare & seller metadata for a shortlisted `offer_id` |
| `get_booking_link` | Compare live seller quotes (airline direct, Kiwi.com, OTAs) and retrieve verified checkout links |

### Key `search_flights` Parameters

| Parameter | Type | Description |
|---|---|---|
| `origin` | `string` | Origin city name or 3-letter IATA airport/city code (e.g. `LON`, `JFK`, `Bangkok`) |
| `destination` | `string` | Destination city name or 3-letter IATA code (e.g. `BCN`, `SGN`, `TYO`) |
| `departure_date` | `string` | Outbound date in `YYYY-MM-DD` format |
| `return_date` | `string` | Optional return date (`YYYY-MM-DD`) for round-trip flights |
| `segments` | `object[]` | Optional 2–6 legs `[{"origin":"LON","destination":"TYO","departure_date":"2027-03-10"}, ...]` for multi-city / open-jaw itineraries |
| `flight_number` | `string` | Optional specific flight number filter (e.g. `"BA 177"` or `"BA 177, BA 178"`) to look up and compare OTA/airline seller prices |
| `passengers` | `object` | `{"adults": 1, "children": 0, "infants": 0}` |
| `cabin` | `string` | `economy` (default), `premium_economy`, `business`, or `first` |
| `max_stops` | `integer` | `0` for nonstop only, `1` for up to 1 stop per direction, etc. |
| `include_airlines` | `string[]` | 2-letter IATA codes (`["VJ", "FD"]`), airline names, or alliances (`STAR_ALLIANCE`, `SKYTEAM`, `ONEWORLD`) |
| `exclude_airlines` | `string[]` | Airlines or alliances to exclude |
| `deep_search` | `boolean` | Set `true` (~10–20s) for deeper budget-carrier and mixed-carrier meta-search |
| `market` | `string` | 2-letter ISO country code (`US`, `GB`, `DE`, `TH`, `JP`) to align point-of-sale fares & taxes |
| `currency` | `string` | 3-letter ISO-4217 currency (`USD`, `EUR`, `GBP`, `JPY`, etc.) |
| `sort` | `string` | `best` (default balanced mix), `price`, `duration`, or `stops` |

---

## REST API Quickstart (Zero Dependencies)

### cURL

```bash
curl -sS -X POST https://routeanyday.com/v1/flights/search \
  -H "Content-Type: application/json" \
  -d '{
    "origin": "LON",
    "destination": "BCN",
    "departure_date": "2027-03-10",
    "return_date": "2027-03-14",
    "passengers": {"adults": 1},
    "max_stops": 0,
    "currency": "EUR",
    "limit": 5
  }'
```

### Python (stdlib only — see [`examples/search_flights.py`](examples/search_flights.py))

```bash
python3 examples/search_flights.py LON BCN 2027-03-10 2027-03-14
```

### Node.js / TypeScript (Node 18+ — see [`examples/search_flights.mjs`](examples/search_flights.mjs))

```bash
node examples/search_flights.mjs LON BCN 2027-03-10 2027-03-14
```

> Pass an optional `ROUTEANYDAY_API_KEY` environment variable (free at [routeanyday.com/account](https://routeanyday.com/account)) to unlock **120 searches/day (1,500/month)** instead of the anonymous 30/day limit.

### 1-Click Bot & Agent Sign-In (OAuth 2.0 Device Flow)

Agents and CLIs can obtain a user's free API key (`120/day`, `1,500/month`) without manual copy/paste using RFC 8628 Device Flow:

1. `POST https://routeanyday.com/v1/auth/device` with `{"client_name": "Your Agent"}` → returns `device_code` and `verification_uri_complete`.
2. Send `verification_uri_complete` to the user to approve with **Google or GitHub** in 1 click.
3. Poll `POST https://routeanyday.com/v1/auth/device/token` with `{"device_code": "..."}` every 5 seconds until `200 OK` returns `api_key` (`Authorization: Bearer ...`) and `mcp_url`.

---

## Example Prompts for AI Agents

- *"Find nonstop round-trip flights from Bangkok to Ho Chi Minh City for 2 adults next month, cheapest first, with carry-on baggage details."*
- *"Compare direct flights from New York to Lisbon in May excluding ultra-low-cost carriers, and check if current prices are low or typical."*
- *"Search a multi-city itinerary LON → TYO on Mar 10 and OSA → LON on Mar 20, or check live seller prices for flight BA 177 on Mar 10."*
- *"Run a deep flight search from London to Barcelona next weekend including Ryanair, Vueling, and easyJet."*

---

## License

MIT — see [LICENSE](LICENSE).
