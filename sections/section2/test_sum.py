import unittest

class Calculations:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def get_sum(self):
        return self.a + self.b

class TestCalculations(unittest.TestCase):
    def test_sum(self):
        calc = Calculations(8, 2)
        self.assertEqual(calc.get_sum(), 10, "The sum is wrong.")

if __name__ == "__main__":
    unittest.main()
