from datetime import date
from pydantic import BaseModel

class StockIndicators(BaseModel):
    symbol: str
    as_of_date: date
    close: float
    sma_20: float | None = None
    sma_50: float | None = None
    ema_20: float | None = None
    ema_50: float | None = None
    vwap: float
    average_volume_20: int | None = None
    volatility_30: float | None = None