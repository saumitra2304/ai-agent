# AI Agent Chatbot

This project implements a chatbot powered by the OpenAI SDK. The assistant has
access to multiple specialized agents:

- **News agent**: fetches latest articles from NewsAPI.org.
- **Financial data agent**: retrieves fundamentals and cash flows using Yahoo Finance.
- **Portfolio aggregation agent**: loads a user's portfolio from MongoDB.
- **Summarizer agent**: compresses past conversation to maintain context.

All user and assistant messages are stored in MongoDB. A React front end provides
simple chat interaction with the FastAPI backend.

## Running the project

### Backend
```bash
pip install -r backend/requirements.txt
uvicorn backend.app:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```
