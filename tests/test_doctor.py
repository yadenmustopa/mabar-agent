import unittest
from unittest.mock import patch
from scripts.doctor import report


class DoctorTests(unittest.TestCase):
    def test_canonical_cli_presence_is_not_readiness(self):
        with patch("scripts.doctor.shutil.which", side_effect=lambda name: "/trusted/bin/" + name):
            result = report()
        self.assertTrue(result["detected"]["mabar-agent"])
        self.assertEqual(result["checks"]["mabar_cli_on_path"], "found")
        self.assertEqual(result["status"], "prerequisites_only")
        self.assertFalse(result["runtime_verified"])
        self.assertFalse(result["mcp_verified"])
        for check, status in result["checks"].items():
            if check != "mabar_cli_on_path":
                self.assertEqual(status, "not_run")
        self.assertEqual(result["blockers"], [])

    def test_different_executable_is_not_canonical_cli(self):
        with patch("scripts.doctor.shutil.which", side_effect=lambda name: "/legacy/mabar" if name == "mabar" else None):
            result = report()
        self.assertTrue(result["detected"]["mabar"])
        self.assertFalse(result["detected"]["mabar-agent"])
        self.assertFalse(result["runtime_verified"])
        self.assertEqual(result["checks"]["mabar_cli_on_path"], "not_found")
        self.assertTrue(any("compatibility" in message for message in result["blockers"]))

    def test_missing_cli_does_not_claim_desktop_missing(self):
        with patch("scripts.doctor.shutil.which", return_value=None):
            result = report()
        self.assertFalse(any(result["detected"].values()))
        self.assertEqual(result["status"], "prerequisites_only")
        self.assertTrue(any("desktop-only clients" in message for message in result["blockers"]))
