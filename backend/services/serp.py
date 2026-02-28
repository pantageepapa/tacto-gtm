import httpx
from backend.config import SERPAPI_KEY


async def get_serp_results(query: str, num_results: int = 5) -> list[dict]:
    """
    Returns a list of dicts with 'url' and 'snippet' for each organic result.
    snippet is the search engine's own extracted preview — always available even
    when the full page can't be fetched (bot protection, JS rendering, etc).
    """
    if not SERPAPI_KEY:
        return []
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(
                "https://serpapi.com/search",
                params={
                    "q": query,
                    "engine": "bing",
                    "api_key": SERPAPI_KEY,
                    "num": num_results,
                },
            )
            resp.raise_for_status()
            data = resp.json()
            results = data.get("organic_results", [])
            return [
                {"url": r.get("link", ""), "snippet": r.get("snippet", "")}
                for r in results
                if r.get("link")
            ][:num_results]
    except Exception:
        return []
