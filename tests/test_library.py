import unittest
from src.library import Library

class TestLibrarySprint1(unittest.TestCase):

    def test_add_book_success(self):
        lib = Library()
        lib.add_book(1, "Harry Potter", "Rowling")
        self.assertIn(1, lib.books)

    def test_duplicate_book_error(self):
        lib = Library()
        lib.add_book(1, "Book", "Author")
        with self.assertRaises(ValueError):
            lib.add_book(1, "Another", "Someone")

if __name__ == "__main__":
    unittest.main()
