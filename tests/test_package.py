import json
import re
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
        for name in ("research", "understand", "production", "editing", "generation", "browser", "flow"):
            self.assertTrue((root / "references" / (name + ".md")).exists())
    def test_tab_skill_is_shipped_and_has_no_borrowing_vocabulary(self):
        skill = ROOT / "plugins/mabar/skills/tutup-tab-browser/SKILL.md"
        text = skill.read_text()
        self.assertTrue(text.startswith("---\nname: tutup-tab-browser\n"))
        for needle in ("browser_tabs", "browser_open_page", "browser_close_tab", "flow_busy", "ACTION_TIMEOUT"):
            self.assertIn(needle, text)
        browser = (ROOT / "plugins/mabar/skills/mabar/references/browser.md").read_text()
        self.assertIn("tutup-tab-browser", browser)
        for name in (skill, ROOT / "plugins/mabar/skills/mabar/references/browser.md", ROOT / "docs/setup.md", ROOT / "README.md"):
            lowered = name.read_text().lower()
            for word in ("lease", "reconcile", "heartbeat", "acquire", "fence"):
                self.assertIsNone(re.search(r"\b" + word, lowered), (str(name), word))
        for host in ("claude", "codex"):
            self.assertTrue((ROOT / f"plugins/mabar/.{host}-plugin/plugin.json").exists())

    def test_readme_explains_how_to_install_mabar_control_chrome_for_every_agent(self):
        readme = (ROOT / "README.md").read_text()
        for needle in ("## Mabar Control Chrome", "tutup-tab-browser", "mabar-agent mcp serve", "claude mcp add", "codex mcp add",
                       "examples/mcp.json", "plugins/mabar/skills/tutup-tab-browser/", "browser_tabs", "browser_close_tab", "Chrome extension"):
            self.assertIn(needle, readme)
        for tool in ("browser_open_page", "browser_snapshot", "browser_click", "browser_type", "browser_upload", "browser_stage_file", "browser_verify_file"):
            self.assertIn(tool, readme)

    def test_flow_reference_is_routed_and_public_safe(self):
        root = ROOT / "plugins/mabar/skills/mabar"
        flow = (root / "references/flow.md").read_text()
        for needle in ("mabar-agent flow", "browser_open_profile", "flow credits get", "flow capabilities", "flow validate-request",
                       "accounts list", "flow character build", "character binding verify", "R2V", "tutup-tab-browser"):
            self.assertIn(needle, flow)
        self.assertIn("not a limit Mabar enforces", flow)  # credits are not a Mabar limit
        self.assertIn("the CLI still rejects a request that is not valid", flow)  # not every send is accepted
        self.assertIn("older than this guidance", flow)  # an old runtime that still wants a permit is reported, not worked around
        self.assertIn("same rule as in the `tutup-tab-browser` skill", flow)  # one rule for irreversible actions
        self.assertNotIn("does not refuse sends", flow)
        self.assertIn("approval_required", flow)  # an older runtime still answers this first; the agent must know how to continue
        self.assertIn("Runs directly", flow)  # current Mabar has no approval step for Flow commands
        self.assertIn("--auto-approve", flow)
        for stale in ("budget", "authorized limits"):
            self.assertNotIn(stale, (root / "SKILL.md").read_text().lower())
            self.assertNotIn(stale, (root / "references/generation.md").read_text().lower())
        self.assertIn("references/flow.md", (root / "SKILL.md").read_text())
        self.assertIn("flow.md", (root / "references/generation.md").read_text())
        self.assertIn("flow.md", (root / "references/browser.md").read_text())
        self.assertIn("references/flow.md", (ROOT / "plugins/mabar/skills/tutup-tab-browser/SKILL.md").read_text())
        self.assertIn("Do not add it on your own", flow)  # an older runtime's approval is the user's to give
        for path in (root / "SKILL.md", root / "references/generation.md", root / "references/flow.md",
                     root / "references/browser.md", ROOT / "plugins/mabar/skills/tutup-tab-browser/SKILL.md"):
            text = path.read_text()
            self.assertIsNone(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text), str(path))  # no email address
            self.assertIsNone(re.search(r"(/home/|/mnt/|/Users/|[A-Za-z]:\\Users)", text), str(path))  # no machine path

    def test_no_automatic_mcp(self):
        self.assertFalse((ROOT / "plugins/mabar/.mcp.json").exists())
        self.assertTrue((ROOT / "examples/mcp.json").exists())

    def test_mcp_examples_same_launch_contract(self):
        example = json.loads((ROOT / "examples/mcp.json").read_text())
        self.assertEqual(list(example["mcpServers"]), ["mabar-browser"])
        self.assertEqual(example["mcpServers"]["mabar-browser"], {
            "command": "mabar-agent", "args": ["mcp", "serve"]
        })
        # The TOML example is intentionally a tiny, standalone configuration.
        toml = (ROOT / "examples/codex-mcp.toml").read_text()
        entries = [line.strip() for line in toml.splitlines()
                   if line.strip() and not line.startswith("#")]
        self.assertEqual(entries, [
            "[mcp_servers.mabar-browser]",
            'command = "mabar-agent"',
            'args = ["mcp", "serve"]',
        ])

    def test_no_bundled_registration_or_stale_launch_command(self):
        for path in (ROOT / ".mcp.json", ROOT / "plugins/mabar/.mcp.json"):
            self.assertFalse(path.exists())
        for name in ("README.md", "docs/setup.md", "docs/runtime-contract.md"):
            text = (ROOT / name).read_text()
            self.assertIn("mabar-agent mcp serve", text)
            self.assertNotIn("mabar mcp serve --stdio", text)
