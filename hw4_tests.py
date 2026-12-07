import unittest
from hw4 import parse_input

class TestHelperFunction(unittest.TestCase):
    def test_parse_input(self):
        self.assertEqual(parse_input("filter-gt:Education.Bachelor's Degree or Higher: 60 \n"), ["filter-gt", "Education.Bachelor's Degree or Higher", "60"])

    def test_parse_empty(self):
        self.assertEqual(parse_input(""), [""])
        
if __name__ == "__main__":
    unittest.main()

