import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class PackageTests(unittest.TestCase):
    SKILLS = ("control-chrome", "edit", "flow", "mabar", "product", "research", "video")

    def skill(self, name):
        return (ROOT / "plugins/mabar/skills" / name / "SKILL.md").read_text()

    def test_manifests(self):
        for market in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            data = json.loads((ROOT / market).read_text())
            entry = data["plugins"][0]
            source = entry["source"]
            root = ROOT / (source if isinstance(source, str) else source["path"])
            for host in ("claude", "codex"):
                manifest = json.loads((root / f".{host}-plugin/plugin.json").read_text())
                self.assertEqual(manifest["name"], entry["name"])
                self.assertEqual(manifest["version"], "0.4.0")
            self.assertTrue((root / "skills/mabar/SKILL.md").exists())
    def test_one_english_named_skill_per_job(self):
        folders = sorted(p.name for p in (ROOT / "plugins/mabar/skills").iterdir())
        self.assertEqual(folders, sorted(self.SKILLS))
        readme = (ROOT / "README.md").read_text()
        for name in self.SKILLS:
            text = self.skill(name)
            self.assertTrue(text.startswith("---\nname: %s\ndescription: " % name), name)
            self.assertIn("| `%s` |" % name, readme)
            if name != "mabar":
                self.assertIn("| `%s` |" % name, self.skill("mabar"))

    def test_browser_skill_covers_every_tool_and_has_no_borrowing_vocabulary(self):
        text = self.skill("control-chrome")
        for needle in ("browser_tabs", "browser_profiles", "browser_open_profile", "browser_open_page", "browser_navigate",
                       "browser_snapshot", "browser_screenshot", "browser_click", "browser_type", "browser_key", "browser_scroll",
                       "browser_stage_file", "browser_upload", "browser_verify_file", "browser_close_tab", "flow_busy", "ACTION_TIMEOUT"):
            self.assertIn(needle, text)
        for name in (ROOT / "plugins/mabar/skills/control-chrome/SKILL.md", ROOT / "docs/setup.md", ROOT / "README.md"):
            lowered = name.read_text().lower()
            for word in ("lease", "reconcile", "heartbeat", "acquire", "fence"):
                self.assertIsNone(re.search(r"\b" + word, lowered), (str(name), word))
        for host in ("claude", "codex"):
            self.assertTrue((ROOT / f"plugins/mabar/.{host}-plugin/plugin.json").exists())

    def test_readme_explains_how_to_install_mabar_control_chrome_for_every_agent(self):
        readme = (ROOT / "README.md").read_text()
        for needle in ("## Mabar Control Chrome", "`control-chrome`", "mabar-agent mcp serve", "claude mcp add", "codex mcp add",
                       "examples/mcp.json", "plugins/mabar/skills/control-chrome/", "browser_tabs", "browser_close_tab", "Chrome extension"):
            self.assertIn(needle, readme)
        for tool in ("browser_open_page", "browser_snapshot", "browser_click", "browser_type", "browser_upload", "browser_stage_file", "browser_verify_file"):
            self.assertIn(tool, readme)

    def test_flow_skill_is_routed(self):
        flow = self.skill("flow")
        for needle in ("mabar-agent flow", "browser_open_profile", "flow credits get", "flow capabilities", "flow validate-request",
                       "accounts list", "flow character build` is switched off", "Characters menu", "R2V", "follow the `control-chrome` skill"):
            self.assertIn(needle, flow)
        self.assertIn("not a limit Mabar enforces", flow)  # credits are not a Mabar limit
        self.assertIn("the CLI still rejects a request that is not valid", flow)  # not every send is accepted
        self.assertIn("older than this guidance", flow)  # an old runtime that still wants a permit is reported, not worked around
        self.assertIn("same rule as in the `control-chrome` skill", flow)  # one rule for irreversible actions
        self.assertNotIn("does not refuse sends", flow)
        self.assertIn("approval_required", flow)  # an older runtime still answers this first; the agent must know how to continue
        self.assertIn("Runs directly", flow)  # current Mabar has no approval step for Flow commands
        self.assertIn("--auto-approve", flow)
        self.assertIn("Do not add it on your own", flow)  # an older runtime's approval is the user's to give
        for name in ("mabar", "flow"):
            for stale in ("budget, grant", "authorized limits"):
                self.assertNotIn(stale, self.skill(name).lower())
        self.assertIn("follow the `flow` skill", self.skill("control-chrome"))

    def test_video_skill_has_the_four_goals_and_one_project_per_video(self):
        video = self.skill("video")
        for needle in ("`research`", "`replicate`", "`create`", "`edit`", "\"source\": \"asset\"", "test first",
                       "One Flow project serves one video", "timeline production route"):
            self.assertIn(needle, video)
        for stale in ("adapt (only", "recommend (no production", "budget before executing", "locked elements"):
            self.assertNotIn(stale, video)
        self.assertIn("One Flow project serves one video", self.skill("flow"))
        self.assertNotIn("adapt, create", self.skill("mabar"))

    def test_product_skill_keeps_the_product_rules(self):
        product = self.skill("product")
        for needle in ("product-reference photos", "never assume a product's size", "PATH_OUTSIDE_WORKSPACE", "data.workspace_roots",
                       "Skincare, Perawatan Tubuh, Parfum, Pakaian, Makanan dan Minuman, Lainnya"):
            self.assertIn(needle, product)
        self.assertNotIn("(`dimension`)", product)

    def test_skills_are_public_safe(self):
        for name in self.SKILLS:
            text = self.skill(name)
            self.assertIsNone(re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text), name)  # no email address
            self.assertIsNone(re.search(r"(/home/|/mnt/|/Users/|[A-Za-z]:\\Users)", text), name)  # no machine path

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
