from datetime import date
from pydantic import BaseModel

class StockSummary(BaseModel):
    symbol: str
    start_date: date
    end_date: date
    start_price: float
    end_price: float
    return_percent: float
    period_high: float
    period_low: float
    average_volume: int