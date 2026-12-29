#!/usr/bin/env python3
"""Zero-dependency flight search example using the RouteAnyDay REST API.

Usage:
    python3 examples/search_flights.py LON BCN 2027-03-10 [2027-03-14]
"""

import json
import os
import sys
import urllib.request

API_URL = "https://routeanyday.com/v1/flights/search"


def main() -> None:
    if len(sys.argv) < 4:
        print("Usage: python3 examples/search_flights.py ORIGIN DEST DEPARTURE_DATE [RETURN_DATE]")
        sys.exit(1)

    origin, dest, dep_date = sys.argv[1], sys.argv[2], sys.argv[3]
    ret_date = sys.argv[4] if len(sys.argv) >= 5 else ""

    payload = {
        "origin": origin,
        "destination": dest,
        "departure_date": dep_date,
        "passengers": {"adults": 1},
        "currency": os.environ.get("CURRENCY", "USD"),
        "limit": 5,
    }
    if ret_date:
        payload["return_date"] = ret_date

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "User-Agent": "routeanyday-flights-mcp-example/1.0",
    }
    if api_key := os.environ.get("ROUTEANYDAY_API_KEY", "").strip():
        headers["Authorization"] = f"Bearer {api_key}"

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    insights = data.get("price_insights") or {}
    if insights.get("price_level"):
        low, high = (insights.get("typical_price_range") or [None, None])[:2]
        print(f"Price level: {insights['price_level']} (typical {low}-{high} {insights.get('currency', '')})\n")

    for i, offer in enumerate(data.get("results", []), 1):
        price = offer["price"]
        airlines = ", ".join(offer.get("airlines") or [])
        stops = "Nonstop" if offer.get("stops", 0) == 0 else f"{offer['stops']} stop(s)"
        dur = offer.get("duration_minutes")
        dur_str = f"{dur // 60}h {dur % 60}m" if dur else "n/a"
        print(f"{i}. {price['currency']} {price['amount']} — {airlines} ({stops}, {dur_str})")
        for leg in offer.get("legs") or []:
            print(f"   {leg.get('from')} -> {leg.get('to')}  {leg.get('departure')}  {leg.get('flight_number', '')}")
        if offer.get("booking_url"):
            print(f"   Book: {offer['booking_url']}")


if __name__ == "__main__":
    main()
