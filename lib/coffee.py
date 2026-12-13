#!/usr/bin/env python3


class Coffee:
    """A coffee carried by the bookstore.

    Holds a size and a price. Size is guarded by a property that only
    accepts Small, Medium, or Large. Tipping bumps the price by 1.
    """

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        # seed the backing field so the getter is always safe to call,
        # even when the initial value is rejected by the setter
        self._size = None
        # route through the property so __init__ gets the same guard
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the stored size."""
        return self._size

    @size.setter
    def size(self, value):
        """Only accept Small, Medium, or Large; otherwise print and keep old."""
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Thank the barista and add 1 to the price."""
        print("This coffee is great, here’s a tip!")
        self.price += 1
