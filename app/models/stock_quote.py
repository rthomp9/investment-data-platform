from pydantic import BaseModel

class StockQuote(BaseModel):
    symbol: str
    company: str | None = None
    price: float | None = None
    currency: str | None = None

