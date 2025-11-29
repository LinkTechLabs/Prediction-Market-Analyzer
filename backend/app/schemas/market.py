from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime


class PricePoint(BaseModel):
    timestamp: datetime
    price: float


class MarketBase(BaseModel):
    id: str
    provider: str
    #provider_id: str
    title: str
    url: Optional[str] = None
    current_price: Optional[float] = None
    #trend: Optional[str] = None
    #trend_score: Optional[float] = None
    last_updated: datetime


class Market(MarketBase):
    price_history: List[PricePoint] = []
    ai_summary: Optional[str] = None
