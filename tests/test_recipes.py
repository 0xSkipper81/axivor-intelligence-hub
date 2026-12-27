"""Offline integrity checks for the public examples; no requests or payments."""
import json
import pathlib
import sys
import unittest
from decimal import Decimal
from urllib.parse import urlsplit

KIT = pathlib.Path(__file__).resolve().parents[1] / "axivor-kit"
sys.path.insert(0, str(KIT))
from quote import RECIPES
from recipes_mcp import handle

class RecipeTests(unittest.TestCase):
    def test_inventory(self):
        expected = {"web": (32, 5), "data": (34, 6), "api": (21, 5),
                    "commerce": (22, 6), "crypto": (19, 5), "research": (33, 9)}
        self.assertEqual(len(RECIPES), 161)
        for suite, counts in expected.items():
            items = [r for r in RECIPES.values() if r["suite"] == suite]
            self.assertEqual((len(items), sum(r["workflow"] for r in items)), counts)
            self.assertEqual(sum(r["flagship"] for r in items), 1)
    def test_contracts_and_prices(self):
        for name, r in RECIPES.items():
            with self.subTest(operation=name):
                self.assertIsInstance(r["body"], dict)
                self.assertIsInstance(r["expected"], dict)
                self.assertEqual(Decimal(r["usdc"]) * 1000000, Decimal(r["units"]))
                self.assertRegex(r["recipientHash"], r"^[0-9a-f]{64}$")
                for channel in ("cdp", "payai"):
                    url = urlsplit(r["routes"][channel])
                    self.assertEqual((url.scheme, url.netloc), ("https", "ax-x201-vgd7cd74bq-ew.a.run.app"))
                    self.assertTrue(url.path.endswith("/" + name))
                    self.assertFalse(url.query or url.fragment)
    def test_offline_mcp(self):
        for name in RECIPES:
            with self.subTest(operation=name):
                res = handle({"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                              "params": {"name": "axivor_recipe", "arguments": {"operation": name}}})
                result = res["result"]
                self.assertFalse(result["isError"])
                label, data = result["content"][0]["text"].split("\n", 1)
                self.assertIn("Synthetic example only", label)
                self.assertEqual(json.loads(data), RECIPES[name])

if __name__ == "__main__":
    unittest.main()
