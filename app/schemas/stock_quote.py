from sqlalchemy import Float, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.database import Base

class StockQuoteDB(Base):
    __tablename__ = "stock_quotes"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )

    symbol: Mapped[str] = mapped_column(
        String(10),
        index=True,
    )

    company: Mapped[str] = mapped_column(
        String(255),
    )

    price: Mapped[float] = mapped_column(
        Float,
    )

    currency: Mapped[str] = mapped_column(
        String(10)
    )