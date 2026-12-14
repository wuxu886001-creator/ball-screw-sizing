"""End-to-end tests for the command-line entry point."""
from pathlib import Path
import subprocess
import sys
import unittest


BASE = ["--speed", "300", "--lead", "10", "--force", "500", "--efficiency", "0.9"]


class CliTest(unittest.TestCase):
    def run_cli(self, *flags):
        script = Path(__file__).with_name("sizing.py")
        return subprocess.run([sys.executable, "-X", "utf8", str(script), *BASE, *flags],
                              capture_output=True, text=True, encoding="utf-8", check=False)

    def test_existing_single_candidate_output(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.splitlines(), [
            "Speed: 1800.00 rpm",
            "Steady-load torque: 0.884 N·m",
            "Speed check: not checked",
        ])

    def test_compare_with_independent_limits(self):
        result = self.run_cli("--max-rpm", "1700", "--compare-lead", "20",
                              "--compare-max-rpm", "950")
        self.assertEqual(result.returncode, 0)
        self.assertIn("A | 10 | 1800.00 | 0.884 | over supplied limit", result.stdout)
        self.assertIn("B | 20 | 900.00 | 1.768 | within supplied limit", result.stdout)

    def test_missing_second_limit_is_not_inherited(self):
        result = self.run_cli("--max-rpm", "1700", "--compare-lead", "20")
        self.assertEqual(result.returncode, 0)
        self.assertIn("B | 20 | 900.00 | 1.768 | not checked", result.stdout)

    def test_second_limit_requires_second_lead(self):
        result = self.run_cli("--compare-max-rpm", "950")
        self.assertEqual(result.returncode, 2)
        self.assertIn("requires --compare-lead", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_invalid_second_lead_produces_no_partial_output(self):
        result = self.run_cli("--compare-lead", "0")
        self.assertEqual(result.returncode, 2)
        self.assertIn("positive lead", result.stderr)
        self.assertEqual(result.stdout, "")
