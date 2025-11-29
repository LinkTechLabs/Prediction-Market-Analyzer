from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import markets
from app.services.db_service import create_db_pool, close_db_pool

"""
This is the main entry point of the application. It creates a FastAPI instance
and defines various routes and their corresponding handlers.

The FastAPI instance is configured with the title "Prediction Market Analyzer API".

The `/health` route is defined to return a simple health check response.

It is used to check the health of the application.
"""
app = FastAPI(title="Prediction Market Analyzer API")

@app.on_event("startup")
async def startup_event():
    # Call the async function to create the global pool when the app starts
    await create_db_pool()
    print("Database pool created.")


@app.on_event("shutdown")
async def shutdown_event():
    # Call the async function to close the global pool when the app shuts down
    await close_db_pool()
    print("Database pool closed.")

origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(markets.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
