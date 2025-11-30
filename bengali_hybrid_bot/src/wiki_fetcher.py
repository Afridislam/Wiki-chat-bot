# src/wiki_fetcher.py  (replace existing file)
import requests

HEADERS = {"User-Agent": "BengaliHybridBot/1.0 (+you@example.com)"}

def wiki_search_first(query, lang="bn", timeout=8):
    """
    Use MediaWiki search to get the best page title for a free-text query.
    Returns best title string or None.
    """
    base = f"https://{lang}.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "format": "json",
        "srlimit": 1,
    }
    try:
        r = requests.get(base, params=params, headers=HEADERS, timeout=timeout)
        j = r.json()
        hits = j.get("query", {}).get("search", [])
        if hits:
            return hits[0].get("title")
    except Exception:
        return None
    return None

def fetch_wikipedia_summary(query, timeout=8):
    """
    Robust fetch:
    1) Try BN wiki direct title/extract
    2) If not found, search BN wiki for best match and fetch that
    3) If still not found, fallback to EN wiki (search then fetch)
    Returns dict: {title, extract, link} or None
    """
    try:
        # 1) try direct title on Bengali wiki (handles exact titles and redirects)
        url_bn = "https://bn.wikipedia.org/w/api.php"
        params = {
            "action": "query",
            "format": "json",
            "prop": "extracts",
            "exintro": True,
            "explaintext": True,
            "redirects": 1,
            "titles": query,
            "utf8": 1
        }
        r = requests.get(url_bn, params=params, headers=HEADERS, timeout=timeout)
        data = r.json()
        pages = data.get("query", {}).get("pages", {})
        for pid, page in pages.items():
            if page.get("extract"):
                title = page.get("title", query)
                extract = page["extract"].strip()
                link = f"https://bn.wikipedia.org/wiki/{title.replace(' ', '_')}"
                return {"title": title, "extract": extract, "link": link}

        # 2) if not found directly, do a search to find best title and fetch it
        best = wiki_search_first(query, lang="bn", timeout=timeout)
        if best:
            # fetch extract for that title
            params["titles"] = best
            r2 = requests.get(url_bn, params=params, headers=HEADERS, timeout=timeout)
            d2 = r2.json()
            pages2 = d2.get("query", {}).get("pages", {})
            for pid, page in pages2.items():
                if page.get("extract"):
                    title = page.get("title", best)
                    extract = page["extract"].strip()
                    link = f"https://bn.wikipedia.org/wiki/{title.replace(' ', '_')}"
                    return {"title": title, "extract": extract, "link": link}

        # 3) fallback to English: try direct title then search
        url_en = "https://en.wikipedia.org/w/api.php"
        params_en = params.copy()
        params_en["titles"] = query
        r3 = requests.get(url_en, params=params_en, headers=HEADERS, timeout=timeout)
        d3 = r3.json()
        pages3 = d3.get("query", {}).get("pages", {})
        for pid, page in pages3.items():
            if page.get("extract"):
                title = page.get("title", query)
                extract = page["extract"].strip()
                link = f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"
                return {"title": title, "extract": extract, "link": link}

        # english search
        best_en = wiki_search_first(query, lang="en", timeout=timeout)
        if best_en:
            params_en["titles"] = best_en
            r4 = requests.get(url_en, params=params_en, headers=HEADERS, timeout=timeout)
            d4 = r4.json()
            pages4 = d4.get("query", {}).get("pages", {})
            for pid, page in pages4.items():
                if page.get("extract"):
                    title = page.get("title", best_en)
                    extract = page["extract"].strip()
                    link = f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}"
                    return {"title": title, "extract": extract, "link": link}

    except Exception:
        return None
    return None

