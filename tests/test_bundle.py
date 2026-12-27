"""Run the exact packaged process, without a network or wallet."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]


class BundleTest(unittest.TestCase):
    def test_stdio(self):
        with tempfile.TemporaryDirectory(prefix="axivor test ") as temp:
            path = Path(temp)
            bundle = path / "axivor-recipes.mcpb"
            subprocess.run([sys.executable, "-IB", ROOT / "mcp/build.py", bundle], check=True)
            with zipfile.ZipFile(bundle) as z:
                self.assertEqual(set(z.namelist()), {
                    "LICENSE", "manifest.json", "server/recipes_mcp.py", "server/recipes.json"})
                z.extractall(path)
            manifest = json.loads((path / "manifest.json").read_text())
            config = manifest["server"]["mcp_config"]
            args = [x.replace("${__dirname}", temp) for x in config["args"]]
            recipes = json.loads((path / "server/recipes.json").read_text())
            self.assertEqual(len(recipes), 161)
            def request(i, method, **params):
                return {"jsonrpc":"2.0", "id":i, "method":method, "params":params}
            calls = [
                request(0, "initialize", protocolVersion="2025-11-25",
                        capabilities={}, clientInfo={"name":"recipe-test","version":"1"}),
                {"jsonrpc":"2.0", "method":"notifications/initialized"},
                request(1, "tools/list"),
                *[request(i,"tools/call",name="axivor_recipe",arguments={"operation":name})
                  for i,name in enumerate(recipes, 2)],
                request(163,"tools/call",name="axivor_recipe",arguments={"operation":"other"}),
                request(164,"tools/call",name="purchase",arguments={}),
            ]
            run = subprocess.run([config["command"], *args], input="".join(
                json.dumps(call)+"\n" for call in calls), text=True, cwd=temp,
                capture_output=True, timeout=20, check=True)
            results = [json.loads(line) for line in run.stdout.splitlines()]
            self.assertEqual([r["id"] for r in results], list(range(165)))
            self.assertEqual(results[0]["result"]["serverInfo"]["version"], manifest["version"])
            tool, = results[1]["result"]["tools"]
            self.assertEqual(tool["name"], "axivor_recipe")
            self.assertEqual(tool["inputSchema"]["properties"]["operation"]["enum"], sorted(recipes))
            for i, recipe in enumerate(recipes.values(), 2):
                label, data = results[i]["result"]["content"][0]["text"].split("\n", 1)
                self.assertIn("Synthetic", label)
                self.assertEqual(json.loads(data), recipe)
            self.assertTrue(results[-2]["result"]["isError"])
            self.assertEqual(results[-1]["error"]["code"], -32601)


if __name__ == "__main__":
    unittest.main()
