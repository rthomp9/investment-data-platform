from datetime import date
from app.providers.yahoo_provider import YahooProvider

class StockService:
    def __init__(self):
        self.provider = YahooProvider()

    def get_quote(self, symbol):
        return self.provider.get_quote(symbol)
    
    def get_history(
            self,
            symbol: str,
            start: date,
            end: date,
    ) -> list[dict]:
        return self.provider.get_history(symbol, start, end)
    
    def get_summary(
            self,
            symbol: str,
            start: date,
            end: date,
    ) -> dict:
        history = self.get_history(symbol, start, end)

        first_record = history[0]
        last_record = history[-1]

        start_price = first_record["close"]
        end_price = last_record["close"]

        return_percent = ((end_price - start_price) / start_price) * 100

        return {
            "symbol": symbol.upper(),
            "start_date": first_record["date"],
            "end_date": last_record["date"],
            "start_price": start_price,
            "end_price": end_price,
            "return_percent": round(return_percent, 2),
            "period_high": max(record["high"] for record in history),
            "period_low": min(record["low"] for record in history),
            "average_volume": round(
                sum(record["volume"] for record in history) / len(history)
            )
        }
    def get_indicators(
            self,
            symbol: str,
            start: date,
            end: date,
    ) -> dict:
        history = self.get_history(symbol, start, end)
        
        if not history:
            raise ValueError(f"No historical data found for {symbol.upper()}")
        
        closes = [record["close"] for record in history]

        sma_20 = (
            sum(closes[-20:]) / 20
            if len(closes) > 20
            else None
        )

        sma_50 = (
            sum(closes[-50:]) / 50
            if len(closes) > 50
            else None
        )

        ema_20 = (
            
        )

        ema_50 = (

        )

        weighted_price_total = 0.0
        total_volume = 0

        for record in history:
            typical_price = (
                record["high"]
                + record["low"]
                + record["close"]
            ) / 3

            weighted_price_total += typical_price * record["volume"]
            total_volume += record["volume"]

        if total_volume == 0:
            raise ValueError("VWAP cannot be calculated.")

        vwap = weighted_price_total / total_volume
        latest = history[-1]

        return {
            "symbol": symbol.upper(),
            "as_of_date": latest["date"],
            "close": latest["close"],
            "sma_20": round(sma_20, 2) if not None else None,
            "sma_50": round(sma_50, 2) if not None else None,
            "vwap": round(vwap, 2)
        }
    
    def get_indicator_history(
            self,
            symbol: str,
            start: date,
            end: date, 
    ) -> list[dict]:
        history = self.get_history(symbol, start, end)

        if not history:
            raise ValueError(f"No historical data found for {symbol.upper()}")
        
        result: list[dict] = []

        cumulative_weighted_price = 0.0
        cumulative_volume = 0
        
        for index, record in enumerate[history]:
            closes_to_date = [
                item["close"]
                for item in history[: index + 1]
            ]

            sma_20 = (
                sum(closes_to_date[-20:1]) / 20
                if len(closes_to_date) >= 20
                else None
            )

            sma_50 = (
                sum(closes_to_date[-50:1]) / 50
                    if len(closes_to_date) >= 50
                    else None
            )

            typical_price = (
                record["high"]
                + record["low"]
                + record["close"]
            ) / 3

            cumulative_weighted_price = typical_price * record["volume"]
            cumulative_volume += record["volume"]

            vwap = (
                cumulative_weighted_price * cumulative_volume
                if cumulative_volume > 0
                else 0.0
            )

            result.append(
                {
                    "date": record["date"],
                    "close": record["close"],
                    "sma_20": round(sma_20, 2),
                    "sma_50": round(sma_50, 2),
                    "vwap": round(vwap, 2),
                }
            )

        return result

