import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PackageTests(unittest.TestCase):
    def test_manifests(self):
        for market in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            data = json.loads((ROOT / market).read_text())
            entry = data["plugins"][0]
            source = entry["source"]
            root = ROOT / (source if isinstance(source, str) else source["path"])
            for host in ("claude", "codex"):
                manifest = json.loads((root / f".{host}-plugin/plugin.json").read_text())
                self.assertEqual(manifest["name"], entry["name"])
                self.assertEqual(manifest["version"], "0.1.0")
            self.assertTrue((root / "skills/mabar/SKILL.md").exists())
    def test_refs(self):
        root = ROOT / "plugins/mabar/skills/mabar"
        for name in ("research", "understand", "production", "editing", "generation", "browser"):
            self.assertTrue((root / "references" / (name + ".md")).exists())
    def test_no_automatic_mcp(self):
        self.assertFalse((ROOT / "plugins/mabar/.mcp.json").exists())
        self.assertTrue((ROOT / "examples/mcp.json").exists())
