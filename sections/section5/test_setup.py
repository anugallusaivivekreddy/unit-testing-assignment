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
    def setUp(self):
        self.calc = Calculations(8, 2)

    def test_sum(self):
        self.assertEqual(self.calc.get_sum(), 10, "The sum is wrong.")

    def test_diff(self):
        self.assertEqual(self.calc.get_difference(), 6, "The difference is wrong.")

    def test_product(self):
        self.assertEqual(self.calc.get_product(), 16, "The product is wrong.")

    def test_quotient(self):
        self.assertEqual(self.calc.get_quotient(), 4, "The quotient is wrong.")

if __name__ == "__main__":
    unittest.main()


#& "C:\Users\saivi\AppData\Local\Programs\Python\Python311\python.exe" -m unittest sections/section5/test_setup.py
