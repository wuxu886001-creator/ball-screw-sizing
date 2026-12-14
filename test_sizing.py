import unittest

from sizing import sizing


class SizingTest(unittest.TestCase):
    def test_teaching_example(self):
        rpm, torque, checked = sizing(300, 10, 500, 0.9)
        self.assertEqual(rpm, 1800)
        self.assertAlmostEqual(torque, 0.8841941283)
        self.assertIsNone(checked)

    def test_catalog_limit(self):
        self.assertIs(sizing(300, 10, 500, 0.9, 1800)[2], True)
        self.assertIs(sizing(300, 10, 500, 0.9, 1799)[2], False)

    def test_stationary_unloaded(self):
        self.assertEqual(sizing(0, 10, 0, 1), (0, 0, None))

    def test_invalid_inputs(self):
        for args in [(1, 0, 1, 1), (-1, 1, 1, 1), (1, 1, -1, 1),
                     (1, 1, 1, 0), (1, 1, 1, 1.1), (float("nan"), 1, 1, 1),
                     (1, 1, 1, 1, 0)]:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    sizing(*args)


if __name__ == "__main__":
    unittest.main()
