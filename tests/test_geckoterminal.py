import unittest

from src import geckoterminal

POOL = {"data": [{"attributes": {
    "name": "BONK / SOL", "address": "pool",
    "base_token_price_usd": "0.1", "reserve_in_usd": "5000",
    "volume_usd": {"h24": "100"}, "price_change_percentage": {"h24": "1.5"},
    "pool_created_at": "2026-01-01T00:00:00Z",
}}]}


class TestGeckoTerminal(unittest.TestCase):
    def test_trending_maps_pools(self):
        rows = geckoterminal.trending(fetch=lambda url: POOL)
        self.assertEqual(rows[0]["name"], "BONK / SOL")
        self.assertEqual(rows[0]["reserve_usd"], "5000")


if __name__ == "__main__":
    unittest.main()
