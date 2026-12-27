import unittest
from types import SimpleNamespace
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from frameworks.recipes import one_text


class AdapterShapes(unittest.TestCase):
    def test_supported(self):
        block = {"type": "text", "text": "sample"}
        for value in ("sample", [block], {"content": [block]},
                      SimpleNamespace(content=[SimpleNamespace(**block)], isError=False)):
            self.assertEqual(one_text(value), "sample")

    def test_reject_ambiguous_or_failed(self):
        text = {"type": "text", "text": "sample"}
        for value in (None, [], "", " ", [text, text], [text, {"type": "image"}],
                      [{"type": "image", "text": "sample"}],
                      {"is_error": True, "content": [text]},
                      SimpleNamespace(isError=True, content=[text])):
            with self.subTest(value=value), self.assertRaises(ValueError):
                one_text(value)
