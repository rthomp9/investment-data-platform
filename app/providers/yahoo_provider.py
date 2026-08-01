from datetime import date
import yfinance as yf

class YahooProvider:
    def get_quote(self, symbol: str):
        stock = yf.Ticker(symbol)
        info = stock.info

        return {
            "symbol": symbol.upper(),
            "company": info.get("longName"),
            "price": info.get("currentPrice"),
            "currency": info.get("currency")
        }
    
    def get_history(self, symbol: str, 
                    start: date, 
                    end: date,
                    ) -> list[dict]: 
            stock = yf.Ticker(symbol)

            history = stock.history(start=start.isoformat(), 
                                    end=end.isoformat(),
                                    auto_adjust=False)
            
            if history.empty:
                 raise ValueError(f"No historical data found for {symbol.upper()}")
            
            return [
                 {
                      "date": index.date(),
                      "open": round(float(row["Open"]), 2),
                      "high": round(float(row["High"]), 2),
                      "low": round(float(row["Low"]), 2),
                      "close": round(float(row["Close"]), 2),
                      "volume": int(row["Volume"]),
                 }
                 for index, row in history.iterrows()
            ]
    