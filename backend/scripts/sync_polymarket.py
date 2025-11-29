# backend/scripts/sync_polymarket.py

import asyncio
from app.services.polymarket_service import fetch_polymarket_markets
# Import the pool manager from db_service
from app.services.db_service import write_market, create_db_pool, close_db_pool

async def sync():
    # 1. CREATE the connection pool (MUST AWAIT)
    await create_db_pool()
    
    # 2. Await the fetcher to get all market data
    markets = await fetch_polymarket_markets()
    
    # 3. Iterate and await each market write operation
    for m in markets:
        await write_market(m)
        
    print(f"Synced {len(markets)} markets.")
    
    # 4. Close the connection pool
    await close_db_pool()

if __name__ == "__main__":
    # The asyncio.run() function handles starting the top-level async function
    asyncio.run(sync())