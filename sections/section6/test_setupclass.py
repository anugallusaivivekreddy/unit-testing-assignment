import unittest

class Calculations:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def get_sum(self): return self.a + self.b
    def get_difference(self): return self.a - self.b
    def get_product(self): return self.a * self.b
    def get_quotient(self): return self.a / self.b

class TestCalculations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.calc = Calculations(8, 2)

    def test_sum(self):
        self.assertEqual(self.calc.get_sum(), 10)

    def test_diff(self):
        self.assertEqual(self.calc.get_difference(), 6)

    def test_product(self):
        self.assertEqual(self.calc.get_product(), 16)

    def test_quotient(self):
        self.assertEqual(self.calc.get_quotient(), 4)

if __name__ == "__main__":
    unittest.main()
