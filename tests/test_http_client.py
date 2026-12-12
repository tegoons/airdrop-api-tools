import json
import unittest
from unittest.mock import patch

from src.http_client import get_json


class FakeResponse:
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def read(self):
        return json.dumps({"ok": True}).encode()


class TestHttpClient(unittest.TestCase):
    def test_get_json_decodes_body(self):
        with patch("urllib.request.urlopen", return_value=FakeResponse()):
            self.assertEqual(get_json("https://example.com"), {"ok": True})


if __name__ == "__main__":
    unittest.main()
