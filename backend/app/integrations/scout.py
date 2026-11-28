"""SearXNG discovery + Trafilatura extraction. Never call without a policy approval."""
import os
import httpx
import trafilatura

def discover(query: str, country: str | None = None) -> list[dict]:
    params = {"q": f"{query} {country or ''}".strip(), "format": "json", "language": "en"}
    response = httpx.get(f"{os.getenv('SEARXNG_URL', 'http://searxng:8080')}/search", params=params, timeout=10)
    response.raise_for_status()
    return [{"url": r["url"], "title": r.get("title", ""), "publisher": r.get("engine")} for r in response.json().get("results", [])[:10]]

def extract(url: str) -> dict | None:
    downloaded = trafilatura.fetch_url(url)
    if not downloaded: return None
    document = trafilatura.extract(downloaded, url=url, output_format="json", with_metadata=True, deduplicate=True)
    return None if not document else {"url": url, "document": document}
