"""DexScreener lookups (public, keyless endpoints)."""
import urllib.parse

from .http_client import get_json


def _pair_row(p):
    return {
        "chain": p.get("chainId"),
        "dex": p.get("dexId"),
        "pair": f"{p['baseToken']['symbol']}/{p['quoteToken']['symbol']}",
        "token": p["baseToken"]["address"],
        "price_usd": p.get("priceUsd"),
        "liquidity_usd": (p.get("liquidity") or {}).get("usd"),
        "volume_24h": (p.get("volume") or {}).get("h24"),
        "change_24h_pct": (p.get("priceChange") or {}).get("h24"),
        "url": p.get("url"),
    }


def search(query, limit=5, fetch=get_json):
    q = urllib.parse.quote(query)
    data = fetch(f"https://api.dexscreener.com/latest/dex/search?q={q}")
    return [_pair_row(p) for p in (data.get("pairs") or [])[:limit]]


def token(chain, address, limit=5, fetch=get_json):
    data = fetch(f"https://api.dexscreener.com/tokens/v1/{chain}/{address}")
    pairs = data if isinstance(data, list) else data.get("pairs") or []
    return [_pair_row(p) for p in pairs[:limit]]
