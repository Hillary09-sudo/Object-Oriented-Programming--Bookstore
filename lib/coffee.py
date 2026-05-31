class Coffee:
    VALID_SIZES = {"Small", "Medium", "Large"}

    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value not in self.VALID_SIZES:
            print("size must be Small, Medium, or Large")
            self._size = None
        else:
            self._size = value

    def tip(self):
        print("This coffee is great, here’s a tip!")
        try:
            self.price += 1
        except TypeError:
            pass
