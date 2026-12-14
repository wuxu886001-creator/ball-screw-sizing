"""Cross-check two separate examples published by THK.

Source: https://www.thk.com/us/en/products/ball_screw/
This is a reference comparison, not a field test or a product approval.
"""
import unittest

from sizing import sizing


class ManufacturerReferenceTest(unittest.TestCase):
    def test_thk_wtf3060_feed_speed(self):
        # THK reports 2 m/s at 2,000 rpm with a 60 mm lead.
        # Load and efficiency are placeholders and are not compared.
        rpm, _, checked = sizing(2000, 60, 0, 1)
        self.assertAlmostEqual(rpm, 2000.0)
        self.assertIsNone(checked)

    def test_thk_rolling_guide_load_torque(self):
        # Published example: 14.7 N, 10 mm/rev, efficiency 0.96.
        # The 24.4 N·mm reference is rounded; speed is not published.
        _, torque_nm, _ = sizing(0, 10, 14.7, 0.96)
        self.assertAlmostEqual(torque_nm * 1000, 24.4, delta=0.05)
