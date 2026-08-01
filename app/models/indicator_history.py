from datetime import date
from pydantic import BaseModel

class IndicatorHistoryPoint(BaseModel):
    symbol: str
    date: date
    close: float
    sma_20: float | None = None
    sma_50: float | None = None
    ema_20: float | None = None
    ema_50: float | None = None
    vwap: float
    avg_volume_20: int | None = None
    volatility_30: float | None = None