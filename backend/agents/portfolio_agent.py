from pymongo.mongo_client import MongoClient


def get_portfolio(user_id: str, client: MongoClient):
    try:
        db = client["chatbot"]
        portfolios = db["portfolios"]
        portfolio = portfolios.find_one({"user_id": user_id})
        if portfolio:
            portfolio.pop("_id", None)
        return portfolio or {}
    except Exception:
        return {}
