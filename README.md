# Bookstore OOP Lab

This repository contains two Python classes that model bookstore objects:

- `lib/book.py` — `Book` class with `title`, `page_count`, and `turn_page()`.
- `lib/coffee.py` — `Coffee` class with `size`, `price`, and `tip()`.

## Requirements

- Python 3
- `pytest` for running tests

## Run tests

```bash
pip install pytest
pytest -q
```

## Class behavior

### Book
- `title`: required
- `page_count`: must be an integer; otherwise, prints an error and stores `None`
- `turn_page()`: prints a page-turning message

### Coffee
- `size`: must be `Small`, `Medium`, or `Large`; otherwise prints an error and stores `None`
- `price`: stored as a numeric value
- `tip()`: prints a tip message and increases the price by 1
