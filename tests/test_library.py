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

    def test_borrow_book(self):
        lib = Library()
        lib.add_book(1, "HP", "Rowling")
        lib.borrow_book(1)
        self.assertEqual(lib.books[1]["status"], "Borrowed")

    def test_borrow_unavailable_book(self):
        lib = Library()
        lib.add_book(1, "HP", "Rowling")
        lib.borrow_book(1)
        with self.assertRaises(ValueError):
            lib.borrow_book(1)

    def test_return_book(self):
        lib = Library()
        lib.add_book(1, "HP", "Rowling")
        lib.borrow_book(1)
        lib.return_book(1)
        self.assertEqual(lib.books[1]["status"], "Available")

    def test_generate_report(self):
        lib = Library()
        lib.add_book(1, "HP", "Rowling")
        report = lib.generate_report()

        self.assertIn("ID | Title | Author | Status", report)
        self.assertIn("HP", report)

if __name__ == "__main__":
    unittest.main()
