import unittest

from app import greet


class TestApp(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_greet_empty_or_whitespace(self):
        self.assertEqual(greet(""), "Hello, stranger!")
        self.assertEqual(greet("   \t\n"), "Hello, stranger!")


if __name__ == "__main__":
    unittest.main()
