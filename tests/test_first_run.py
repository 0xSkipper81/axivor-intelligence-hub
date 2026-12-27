"""Reproduce the selection path without a live call."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "axivor-kit"


def run(*args):
    return subprocess.check_output(
        [sys.executable, "-IB", "tutorials/run.py", *args], cwd=ROOT, text=True)


class FirstRun(unittest.TestCase):
    def test_decisions(self):
        recipes = json.loads((KIT / 'recipes.json').read_text())
        readme = (ROOT / 'README.md').read_text()
        catalog = (ROOT / 'CATALOG.md').read_text()
        plans = json.loads(run("all", "--show", "plan"))
        self.assertEqual(len(plans), 7)
        menu = run().splitlines()
        self.assertEqual(len(menu), len(plans))
        for line, item in zip(menu, plans):
            cmd = line.split(' → ')[1]
            case = cmd.split()[-1]
            self.assertIn(f'`{cmd}`', readme)
            self.assertEqual(item, json.loads(run(case, "--show", "plan")))
            key = item['operation']
            row, = [s for s in catalog.splitlines() if s.startswith(f'| `{key}` |')]
            self.assertIn(f"`{item['operationId']}`", row)
            recipe = recipes[key]
            self.assertTrue(recipe['workflow'])
            self.assertEqual(item['routes'], recipe['routes'])
            self.assertEqual(item['usdc'], recipe['usdc'])
            self.assertEqual(item['synthetic_result'], recipe['expected']['markdown'])
            narrow = item['narrower']
            self.assertFalse(recipes[narrow['operation']]['workflow'])
            self.assertEqual(narrow['usdc'], recipes[narrow['operation']]['usdc'])
            self.assertIn(f'python3 axivor-kit/quote.py {key} cdp', run(case))

    def test_incomplete_quote(self):
        stub = """
import http.client,runpy,sys
from unittest.mock import Mock
reply = Mock(status=402)
reply.getheader.return_value = None
http.client.HTTPSConnection = Mock()
http.client.HTTPSConnection.return_value.getresponse.return_value = reply
sys.argv = ['quote.py', 'verify_claim', 'cdp']
runpy.run_path('quote.py',run_name='__main__')
"""
        result = subprocess.run([sys.executable,'-IB','-c',stub],cwd=KIT,
                                capture_output=True,text=True)
        self.assertNotEqual(result.returncode,0)
        self.assertIn('No payment sent',result.stderr)
        self.assertNotIn('Traceback',result.stderr)
