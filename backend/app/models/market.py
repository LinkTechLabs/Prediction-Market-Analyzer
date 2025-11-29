from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

class PricePoint(BaseModel):
    timestamp: datetime
    price: float # 0-1 as probability or raw price depending on source

class Market(BaseModel):
    id: int     # internal ID 9could mirror provider_id)
    provider: str   # "polymarket" | "kalshi" | "other"
    provider_id: str    # original market ID from the provider
    title: str
    category: Optional[str] = None
    url: Optional[str] = None

    current_price: float    # normalized probability 0-1
    price_history: List[PricePoint] = []

    trend: Optional[str] = None     # "up" | "down" | "flat"
    trend_score: Optional[float] = None     # e.g., slope or % change

    last_updated: datetime
    ai_summary: Optional[str] = None

    
    