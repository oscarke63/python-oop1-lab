#!/usr/bin/env python3


class Book:
    """A book carried by the bookstore.

    Holds a title and a page count. The page count is guarded by a
    property so a non-integer assignment is rejected with a message
    instead of silently corrupting the object.
    """

    def __init__(self, title, page_count):
        # title is stored as-is; no validation required by the spec
        self.title = title
        # seed the backing field so the getter is always safe to call,
        # even when the initial value is rejected by the setter
        self._page_count = 0
        # route through the property so __init__ gets the same guard
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the stored page count."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        """Only accept integers; otherwise print and keep the old value."""
        if isinstance(value, int) and not isinstance(value, bool):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Simulate reading a page."""
        print("Flipping the page...wow, you read fast!")
