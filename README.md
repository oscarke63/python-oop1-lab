# Object Oriented Programming Lab — Bookstore

A small Python model of two items a bookstore carries: a book and a coffee.
Built as a first exercise in defining classes, instance attributes, properties,
and methods.

## Overview

The project defines two independent classes in `lib/`:

| Class | File | Attributes | Methods |
|---|---|---|---|
| `Book` | `lib/book.py` | `title`, `page_count` | `turn_page()` |
| `Coffee` | `lib/coffee.py` | `size`, `price` | `tip()` |

Both classes guard one attribute with a property so that invalid values are
rejected on **every** assignment, not just at construction time.

## Installation

The project targets Python 3.8+ and has a single runtime dependency for
testing (`pytest`) plus `ipdb` for interactive debugging.

### With pipenv (as specified in the Pipfile)

```console
$ pipenv install
$ pipenv shell
```

### With a plain virtual environment

```console
$ python3 -m venv .venv
$ source .venv/bin/activate
$ pip install pytest ipdb
```

## Usage

```python
from lib.book import Book
from lib.coffee import Coffee

book = Book("And Then There Were None", 272)
book.title          # 'And Then There Were None'
book.page_count     # 272
book.turn_page()    # Flipping the page...wow, you read fast!

coffee = Coffee(size="Large", price=1.50)
coffee.size         # 'Large'
coffee.price        # 1.5
coffee.tip()        # This coffee is great, here’s a tip!
coffee.price        # 2.5
```

### Validation

`Book.page_count` accepts integers only. Anything else prints a message and
leaves the previous value untouched:

```python
book = Book("Cradle", 200)
book.page_count = "not an integer"
# page_count must be an integer
book.page_count     # 200
```

`Coffee.size` accepts `"Small"`, `"Medium"`, or `"Large"` only:

```python
coffee = Coffee(size="Large", price=2.50)
coffee.size = "not an size"
# size must be Small, Medium, or Large
coffee.size         # 'Large'
```

## Running the Tests

```console
$ pytest
```

Or one class at a time, stopping at the first failure:

```console
$ pytest -x lib/testing/book_test.py
$ pytest -x lib/testing/coffee_test.py
```

### Expected output

```console
$ pytest -q
.......                                                                  [100%]
7 passed in 0.01s
```

<!-- Replace the line below with a screenshot of your own passing test run. -->
![Passing test suite](docs/test-results.png)

## Project Structure

```
.
├── lib/
│   ├── book.py              # Book class
│   ├── coffee.py            # Coffee class
│   └── testing/
│       ├── book_test.py     # Book tests
│       ├── coffee_test.py   # Coffee tests
│       └── conftest.py      # pytest docstring-based test naming
├── debug.py                 # ipdb scratchpad for stepping through Book
├── pytest.ini               # pythonpath = . lib
├── Pipfile                  # dependency declarations
└── README.md
```

## Design Notes

**Properties, not plain attributes.** `page_count` and `size` are exposed as
properties backed by `_page_count` and `_size`. The backing name must differ
from the property name — assigning to the property name inside its own setter
would recurse infinitely.

**`__init__` routes through the properties.** Construction assigns to
`self.page_count` and `self.size`, not to the private backing fields, so a bad
value at construction time is caught by the same guard as a bad value later.

**`bool` is excluded from the integer check.** `isinstance(True, int)` is
`True` in Python, so a naive `isinstance(value, int)` would accept `True` as a
page count.

**`VALID_SIZES` is a class-level tuple.** Immutable, so no instance can corrupt
the shared set. A list would be a mutable class attribute shared across every
`Coffee`.

**`tip()` mutates; `turn_page()` does not.** Tipping raises `price` by 1 and
prints. Turning a page only prints. That asymmetry is the only state mutation
in the model.

## License

See [LICENSE.md](LICENSE.md).
