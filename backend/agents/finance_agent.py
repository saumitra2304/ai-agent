import yfinance as yf


def get_financials(ticker: str):
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        cashflow = stock.cashflow.to_dict() if hasattr(stock, "cashflow") else {}
        return {
            "info": info,
            "cashflow": cashflow,
        }
    except Exception:
        return {}
