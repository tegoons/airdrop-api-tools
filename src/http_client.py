"""Tiny JSON-over-HTTPS client using only the standard library."""
import json
import urllib.request

UA = {"User-Agent": "tegoons-airdrop-helper/1.0", "Accept": "application/json"}


def get_json(url, timeout=30):
    """GET a URL and decode the JSON body."""
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))
