from fastapi import FastAPI

from app.api.routes.health import router as health_router
from app.api.routes.stocks import router as stocks_router

from app.services.stock_service import StockService

from app.database.database import Base, engine

app = FastAPI(title="Stock Data API")

Base.metadata.create_all(bind=engine)

app.include_router(health_router)
app.include_router(stocks_router)

service = StockService()

@app.get("/")
def home():
    return {"message": "Stock Data API is running..."}

