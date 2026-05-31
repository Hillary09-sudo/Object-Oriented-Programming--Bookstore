import pytest
from lib.book import Book


def test_book_initialization_with_integer_page_count():
    book = Book("1984", 328)
    assert book.title == "1984"
    assert book.page_count == 328


def test_book_page_count_property_rejects_non_integer():
    book = Book("1984", "three hundred")
    assert book.page_count is None


def test_turn_page_prints_message(capfd):
    book = Book("1984", 328)
    book.turn_page()
    captured = capfd.readouterr()
    assert "Flipping the page...wow, you read fast!" in captured.out
