import os
from dotenv import load_dotenv
import asyncpg

# 1. Load the variables from the local .env file into the environment
load_dotenv()

# 2. Get the DSN string from the environment variable
SUPABASE_DSN = os.getenv("SUPABASE_DSN")

# Global variable to hold the connection pool
db_pool = None

async def create_db_pool():
    global db_pool

    if not SUPABASE_DSN:
        print("ERROR: SUPABASE_DSN not found. Cannot create DB pool.")
        return
    
    db_pool = await asyncpg.create_pool(
        dsn=SUPABASE_DSN,
        min_size=5,
        max_size=10 # Example pool size
    )

async def close_db_pool():
    if db_pool:
        await db_pool.close()

async def write_market(item: dict):
    # 1. Add 'async' to the definition
    global db_pool
    
    if not db_pool:
        # Raise an error if the pool hasn't been created yet
        raise ConnectionError("Database pool is not initialized")

    # 2.  Use 'async with db_pool.acquire()' to safely get a connection
    async with db_pool.acquire() as conn:
        sql = """
            INSERT INTO prediction_markets 
            (id, provider, title, current_price, last_updated)
            VALUES ($1, $2, $3, $4, $5)
        """
        # Execute the query, mapping item values to placeholders
        await conn.execute(
            sql,
            item["id"],
            item["provider"],
            item["title"],
            item["current_price"],
            item["last_updated"],
        )

    return True

async def read_all_markets():
    # 1. Acquire a connection safely from the pool
    async with db_pool.acquire() as connection:

        # 2. Define and await the SQL query (read operation)
        markets = await connection.fetch("""
            SELECT id, provider, title, current_price, last_updated
            FROM prediction_markets
            ORDER BY last_updated DESC;
        """)

        # 3. Convert the asyncpg Records into Python dictionaries for Pydantic
        return [dict(m) for m in markets]