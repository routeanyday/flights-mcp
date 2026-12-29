#!/usr/bin/env node
/**
 * Zero-dependency Node 18+ flight search example using the RouteAnyDay REST API.
 *
 * Usage:
 *   node examples/search_flights.mjs LON BCN 2027-03-10 [2027-03-14]
 */

const [, , origin, destination, departureDate, returnDate] = process.argv;
if (!origin || !destination || !departureDate) {
  console.error("Usage: node examples/search_flights.mjs ORIGIN DEST DEPARTURE_DATE [RETURN_DATE]");
  process.exit(1);
}

const payload = {
  origin,
  destination,
  departure_date: departureDate,
  passengers: { adults: 1 },
  currency: process.env.CURRENCY || "USD",
  limit: 5,
  ...(returnDate ? { return_date: returnDate } : {}),
};

const headers = {
  "Content-Type": "application/json",
  Accept: "application/json",
  "User-Agent": "routeanyday-flights-mcp-example/1.0",
};
if (process.env.ROUTEANYDAY_API_KEY) {
  headers.Authorization = `Bearer ${process.env.ROUTEANYDAY_API_KEY.trim()}`;
}

const res = await fetch("https://routeanyday.com/v1/flights/search", {
  method: "POST",
  headers,
  body: JSON.stringify(payload),
});

if (!res.ok) {
  console.error(`HTTP ${res.status}: ${await res.text()}`);
  process.exit(1);
}

const data = await res.json();
for (const [idx, offer] of (data.results || []).entries()) {
  const airlines = (offer.airlines || []).join(", ");
  const stops = offer.stops === 0 ? "Nonstop" : `${offer.stops} stop(s)`;
  console.log(`${idx + 1}. ${offer.price.currency} ${offer.price.amount} — ${airlines} (${stops})`);
  for (const leg of offer.legs || []) {
    console.log(`   ${leg.from} -> ${leg.to}  ${leg.departure}  ${leg.flight_number || ""}`);
  }
  if (offer.booking_url) {
    console.log(`   Book: ${offer.booking_url}`);
  }
}
