# backend/app/services/polymarket_service.py

from tkinter import ACTIVE
import httpx
import json
from datetime import datetime, UTC
import ast # New import for parsing the price string safely
import asyncio # For running the test block

POLYMARKET_API = "https://gamma-api.polymarket.com/events"

ACTIVE_MARKETS = "?closed=false&limit=20"

async def fetch_polymarket_markets():
    async with httpx.AsyncClient() as client:
        response = await client.get(POLYMARKET_API + ACTIVE_MARKETS, timeout=10)
        # response.raise_for_status() is good for production
    
    raw_events = response.json()

    normalized = []

    # Define acceptable 'YES' outcomes
    YES_OUTCOMES = {"Yes", "Up", "Win", "Pass"}

    for event in raw_events:
        # Loop 1: Iterate over the list of events
        if not isinstance(event, dict):
            continue

        try:
            markets = event.get("markets", [])
        except json.JSONDecodeError:
            continue

        # Loop 2: Iterate over the markets nested inside the current event
        for m in markets:
            if not isinstance(m, dict):
                continue

            try:
                outcomes = json.loads(m.get("outcomes", "[]"))
                prices = json.loads(m.get("outcomePrices", "[]"))
            except json.JSONDecodeError:
                continue

            yes_price = None
            for target_outcome in YES_OUTCOMES:
                if target_outcome in outcomes:
                    # Found the target. Get its index.
                    idx = outcomes.index(target_outcome)
                    
                    if idx < len(prices):
                        try:
                            yes_price = float(prices[idx])
                        except (TypeError, ValueError):
                            yes_price = None
                    break # Exit the inner loop once the price is found

            item = {
                "id": f"poly-{m['id']}",
                "provider": "polymarket",
                "provider_id": m["id"],
                "title": m.get("question"),
                "url": f"https://polymarket.com/market/{m['slug']}",
                "current_price": yes_price,
                "last_updated": datetime.now(UTC),
            }
            normalized.append(item)
            
    return normalized

# --- Testing Block (Executed only when running the file directly) ---
if __name__ == "__main__":
    print("--- Running Local Test ---")
    results = asyncio.run(fetch_polymarket_markets())
    print(f"--- Test Complete: Processed {len(results)} Markets ---")
    print("\n--- All Prices ---")
    for market in results:
        price_output = f"{market.get('current_price') * 100:.2f}%" if market.get('current_price') is not None else "N/A"
        
        # MODIFIED LINE: Include the URL field from the item dictionary
        print(f"Market: {market.get('title')[:40]:<40} | Price: {price_output} | URL: {market.get('url')}")