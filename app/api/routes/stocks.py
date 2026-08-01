from datetime import date

from fastapi import APIRouter, HTTPException, Query

from app.models.indicator_history import IndicatorHistoryPoint
from app.models.stock_indicators import StockIndicators
from app.models.price_history import PriceHistoryPoint
from app.models.stock_quote import StockQuote
from app.models.stock_summary import StockSummary

from app.services.stock_service import StockService

router = APIRouter(
    prefix="/stocks",
    tags=["Stocks"],
)

service = StockService()

#Add quote
@router.get("/{symbol}", response_model=StockQuote)
def get_stock(symbol: str) -> StockQuote:
    return service.get_quote(symbol)

#Add history
@router.get("/{symbol}/history", response_model=list[PriceHistoryPoint],)
def get_stock_history(
    symbol: str,
    start: date = Query(...),
    end: date = Query(...),
) -> list[PriceHistoryPoint]:
    if start >= end:
        raise HTTPException(
            status_code=400,
            detail="Start date must be earlier than end date"
        )
    try:
        return service.get_history(symbol, start, end)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

#Add summary
@router.get("/{symbol}/summary", response_model=StockSummary)
def get_stock_summary(
    symbol: str,
    start: date = Query(...),
    end: date = Query(...),
) -> StockSummary:
    if start >= end:
        raise HTTPException(
            status_code=400,
            detail="Start date must be earlier than end date"
        )
    try:
        return service.get_summary(symbol, start, end)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    
#Add indicators
@router.get("/{symbol}/indicators", response_model=StockIndicators)
def get_stock_indicators(
    symbol: str,
    start: date = Query(...),
    end: date = Query(...),
) -> StockIndicators:
    if start >= end:
        raise HTTPException(
            status_code=400,
            detail="Start date must be earlier than end date"
        )
    try:
        return service.get_indicators(symbol, start, end)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

#Add historical indicators
@router.get("/{symbol}/indicators/history", response_model=IndicatorHistoryPoint)
def get_stock_indicator_history(
    symbol: str,
    start: date = Query(...),
    end: date = Query(...),
) -> list[IndicatorHistoryPoint]:
    if start >= end:
        raise HTTPException(
            status_code=400,
            detail="Start date must be earlier than end date."
        )
    try:
        return service.get_indicator_history(symbol, start, end)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    

    