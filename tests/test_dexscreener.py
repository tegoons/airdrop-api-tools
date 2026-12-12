import unittest

from src import dexscreener

PAIR = {
    "chainId": "solana", "dexId": "raydium",
    "baseToken": {"symbol": "BONK", "address": "addr"},
    "quoteToken": {"symbol": "SOL"},
    "priceUsd": "0.1", "liquidity": {"usd": 1000},
    "volume": {"h24": 50}, "priceChange": {"h24": 2.5},
    "url": "https://dexscreener.com/solana/addr",
}


class TestDexScreener(unittest.TestCase):
    def test_search_maps_pairs(self):
        rows = dexscreener.search("BONK", fetch=lambda url: {"pairs": [PAIR]})
        self.assertEqual(rows[0]["pair"], "BONK/SOL")
        self.assertEqual(rows[0]["liquidity_usd"], 1000)

    def test_token_accepts_list(self):
        rows = dexscreener.token("solana", "addr", fetch=lambda url: [PAIR])
        self.assertEqual(len(rows), 1)


if __name__ == "__main__":
    unittest.main()
