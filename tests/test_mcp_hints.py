"""Exercise the current stdio source separately from the immutable release."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

SERVER = Path(__file__).resolve().parents[1] / "axivor-kit" / "recipes_mcp.py"


class HintsTest(unittest.TestCase):
    def test_stdio(self):
        for version in ("2024-11-05", "2025-03-26", "2025-06-18", "2025-11-25"):
            with self.subTest(version=version):
                calls = [
                    ("initialize", {"protocolVersion": version, "capabilities": {},
                                    "clientInfo": {"name": "offline", "version": "1"}}),
                    ("notifications/initialized", {}),
                    ("tools/list", {}),
                    ("ping", {}),
                ]
                calls.extend([("tools/call", {"name": "axivor_recipe",
                                              "arguments": {"operation": "audit_api_release"}})] * 2)
                requests = []
                for i, (method, params) in enumerate(calls):
                    msg = dict(jsonrpc="2.0", method=method, params=params)
                    if i != 1:
                        msg["id"] = i
                    requests.append(json.dumps(msg))
                run = subprocess.run([sys.executable, "-IB", SERVER],
                                     input="\n".join(requests) + "\n", text=True,
                                     capture_output=True, check=True, timeout=10)
                replies = [json.loads(line) for line in run.stdout.splitlines()]
                self.assertEqual([r["id"] for r in replies], [0, 2, 3, 4, 5])
                init, listing, ping, first, second = [r["result"] for r in replies]
                self.assertEqual(init["protocolVersion"], version)
                tool, = listing["tools"]
                self.assertEqual(tool["name"], "axivor_recipe")
                self.assertEqual(tool["annotations"], {
                    "readOnlyHint": True, "destructiveHint": False,
                    "idempotentHint": True, "openWorldHint": False,
                })
                self.assertEqual(ping, {})
                self.assertFalse(first["isError"])
                self.assertEqual(first, second)
