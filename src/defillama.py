"""DeFiLlama lookups (public, keyless endpoints)."""
import urllib.parse

from .http_client import get_json


def protocol(slug, fetch=get_json):
    data = fetch(f"https://api.llama.fi/protocol/{urllib.parse.quote(slug)}")
    tvl = data.get("tvl") or []
    return {
        "name": data.get("name"),
        "symbol": data.get("symbol"),
        "category": data.get("category"),
        "chains": data.get("chains"),
        "tvl_usd": tvl[-1].get("totalLiquidityUSD") if tvl else None,
        "url": data.get("url"),
        "twitter": data.get("twitter"),
    }


def chains(limit=10, fetch=get_json):
    data = fetch("https://api.llama.fi/v2/chains")
    rows = sorted(data, key=lambda c: c.get("tvl") or 0, reverse=True)[:limit]
    return [{"chain": c.get("name"), "tvl_usd": c.get("tvl"),
             "token": c.get("tokenSymbol")} for c in rows]


def price(ids, fetch=get_json):
    keys = ",".join(f"coingecko:{i}" for i in ids)
    data = fetch(f"https://coins.llama.fi/prices/current/{keys}")
    return data.get("coins") or {}
