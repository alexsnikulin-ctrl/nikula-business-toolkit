import unittest
from website_tco import total

class TestTCO(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(total(400000, 240000, 5), 1600000)
        self.assertEqual(total(700000, 120000, 5), 1300000)
    def test_oneoff(self):
        self.assertEqual(total(10, 5, 2, 3, 4), 27)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            total(10, -5, 2)

if __name__ == "__main__":
    unittest.main()
