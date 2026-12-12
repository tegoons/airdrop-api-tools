"""GeckoTerminal pool lookups (public, keyless endpoints)."""
import urllib.parse

from .http_client import get_json


def _pool_rows(data, limit=5):
    rows = []
    for item in (data.get("data") or [])[:limit]:
        a = item.get("attributes") or {}
        rows.append({
            "name": a.get("name"),
            "address": a.get("address"),
            "price_usd": a.get("base_token_price_usd"),
            "reserve_usd": a.get("reserve_in_usd"),
            "volume_24h": (a.get("volume_usd") or {}).get("h24"),
            "change_24h_pct": (a.get("price_change_percentage") or {}).get("h24"),
            "created_at": a.get("pool_created_at"),
        })
    return rows


def trending(network="solana", limit=5, fetch=get_json):
    url = f"https://api.geckoterminal.com/api/v2/networks/{network}/trending_pools"
    return _pool_rows(fetch(url), limit)


def new_pools(network="solana", limit=5, fetch=get_json):
    url = f"https://api.geckoterminal.com/api/v2/networks/{network}/new_pools"
    return _pool_rows(fetch(url), limit)


def search(query, limit=5, fetch=get_json):
    q = urllib.parse.quote(query)
    return _pool_rows(fetch(f"https://api.geckoterminal.com/api/v2/search/pools?query={q}"), limit)
