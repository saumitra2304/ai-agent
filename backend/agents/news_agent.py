import requests


def get_news(query: str, api_key: str, *, max_results: int = 3):
    if not api_key:
        return []
    url = "https://newsapi.org/v2/everything"
    params = {"q": query, "apiKey": api_key, "pageSize": max_results}
    resp = requests.get(url, params=params, timeout=10)
    if resp.status_code != 200:
        return []
    data = resp.json()
    return [
        {"title": a.get("title"), "url": a.get("url")}
        for a in data.get("articles", [])
    ]
