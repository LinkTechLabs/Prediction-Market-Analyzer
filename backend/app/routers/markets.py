# backend/app/routers/markets.py
from fastapi import APIRouter, Query
from typing import List, Optional
from datetime import datetime, timedelta

from app.schemas.market import Market, MarketBase, PricePoint
from app.services.polymarket_service import fetch_polymarket_markets
from app.services.db_service import read_all_markets

router = APIRouter(prefix="/markets", tags=["markets"])


@router.get("/", response_model=List[MarketBase])
async def list_markets(
    provider: Optional[str] = Query(None, description="polymarket, kalshi"),
    limit: int = Query(20, ge=1, le=100),
):
    # TODO: replace with DynamoDB lookup
    markets = await read_all_markets()
    
    return markets


@router.get("/{market_id}", response_model=Market)
def get_market(market_id: str):
    # TODO: replace with real DB + history lookup
    now = datetime.utcnow()
    history = [
        PricePoint(timestamp=now - timedelta(minutes=30), price=0.55),
        PricePoint(timestamp=now - timedelta(minutes=15), price=0.60),
        PricePoint(timestamp=now, price=0.63),
    ]
    m = Market(
        id=market_id,
        provider="polymarket",
        provider_id="123",
        title="Will Example Event Happen by 2025?",
        url="https://example.com/market/123",
        current_price=0.63,
        trend="up",
        trend_score=0.08,
        last_updated=now,
        price_history=history,
        ai_summary=None,
    )
    return m

