"""Offline examples, prices and routing. No external dependencies."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class TutorialTests(unittest.TestCase):
    def test_examples(self):
        names = ["migration", "api", "web", "commerce", "portfolio", "payments", "research"]
        catalog = json.loads((ROOT / "axivor-kit/recipes.json").read_text())
        def run(*args):
            return subprocess.check_output(
                [sys.executable, "-IB", "tutorials/run.py", *args], cwd=ROOT, text=True)
        results = run("all").splitlines()
        self.assertEqual(len(results), len(names))
        for name, result in zip(names, results):
            with self.subTest(case=name):
                key = result.split(" · ")[0]
                r = catalog[key]
                self.assertEqual(int(r["units"]), 50000)
                self.assertTrue(r["workflow"])
                self.assertEqual(json.loads(run(name, "--show", "input")), r["body"])
                self.assertEqual(json.loads(run(name, "--show", "expected")), r["expected"])
                self.assertEqual(json.loads(run(name, "--show", "routes")), r["routes"])
                self.assertEqual(run(name, "--show", "markdown").strip(), r["expected"]["markdown"].strip())
                page = "portfolio" if name == "payments" else name
                guide = (ROOT / f"tutorials/{page}.md").read_text()
                self.assertIn(f"quote.py {key} cdp", guide)
                self.assertIn("0.050 USDC", guide)


if __name__ == "__main__":
    unittest.main()
