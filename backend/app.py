import os
from typing import List
from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient
from datetime import datetime
from agents.news_agent import get_news
from agents.finance_agent import get_financials
from agents.portfolio_agent import get_portfolio
from agents.summarizer_agent import summarize
from openai import OpenAI

openai_client = OpenAI()

MONGO_URI = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
db = client["chatbot"]
messages_collection = db["messages"]

NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")

app = FastAPI()

class ChatRequest(BaseModel):
    message: str
    ticker: str | None = None
    news_query: str | None = None

class ChatResponse(BaseModel):
    reply: str
    news: list | None = None
    financials: dict | None = None
    portfolio: dict | None = None


def _fetch_history(user_id: str) -> List[dict]:
    return list(messages_collection.find({"user_id": user_id}).sort("timestamp", 1))


def _store_message(user_id: str, role: str, content: str) -> None:
    messages_collection.insert_one(
        {"user_id": user_id, "role": role, "content": content, "timestamp": datetime.utcnow()}
    )


@app.post("/chat/{user_id}", response_model=ChatResponse)
async def chat(user_id: str, request: ChatRequest):
    history = _fetch_history(user_id)
    summary = summarize(history) if history else ""

    news = get_news(request.news_query or "latest", NEWS_API_KEY)
    financials = get_financials(request.ticker) if request.ticker else None
    portfolio = get_portfolio(user_id, client)

    system_context = (
        "You are a helpful assistant with access to news, financial data, and user portfolios."\
        f"\nConversation summary: {summary}\n"
        f"User portfolio: {portfolio}\n"
        f"News: {news}\n"
        f"Financials: {financials}\n"
    )

    completion = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_context},
            {"role": "user", "content": request.message},
        ],
    )

    reply = completion.choices[0].message.content

    _store_message(user_id, "user", request.message)
    _store_message(user_id, "assistant", reply)

    return ChatResponse(reply=reply, news=news, financials=financials, portfolio=portfolio)
