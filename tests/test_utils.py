import unittest
from src.utils import validate_city_name

class TestUtils(unittest.TestCase):
    def test_validate_city_name_empty(self):
        self.assertFalse(validate_city_name(""))

    def test_validate_city_name_valid(self):
        self.assertTrue(validate_city_name("London"))

    def test_validate_city_name_contains_digits(self):
        self.assertFalse(validate_city_name("Paris123"))

if __name__ == "__main__":
    unittest.main()
