import random
import time
from urllib.parse import quote

import requests

BASE_URL = "https://doaj.org/api/search/articles/"


def _parse(article: dict) -> dict:
    bib = article.get("bibjson", {})
    doi = next((i.get("id") for i in bib.get("identifier", [])
                if i.get("type") == "doi"), None)
    links = bib.get("link") or [{}]
    return {
        "source": "DOAJ",
        "title": bib.get("title", ""),
        "authors": "; ".join(a.get("name", "") for a in bib.get("author", [])),
        "year": bib.get("year"),
        "abstract": bib.get("abstract", ""),
        "doi": doi,
        "url": links[0].get("url"),
    }


def query_doaj(query: str, max_items: int = 50, page_size: int = 25) -> list[dict]:
    results, page = [], 1
    while len(results) < max_items:
        endpoint = f"{BASE_URL}{quote(query, safe='')}"
        params = {"page": page,
                  "pageSize": min(page_size, max_items - len(results))}
        try:
            r = requests.get(endpoint, params=params, timeout=30)
            r.raise_for_status()
            articles = r.json().get("results", [])
        except requests.RequestException as e:
            print(f"DOAJ error: {e}")
            break
        if not articles:
            break
        results.extend(_parse(a) for a in articles)
        page += 1
        time.sleep(random.uniform(1.0, 2.0))
    return results