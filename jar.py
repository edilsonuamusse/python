class Jar:
    """A cookie jar with a fixed capacity."""

    def __init__(self, capacity=12):
        # bool is a subclass of int, so it is rejected explicitly
        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity < 0:
            raise ValueError("Invalid capacity")
        self._capacity = capacity
        self._size = 0

    def __str__(self):
        # One cookie emoji per cookie currently in the jar
        return "🍪" * self._size

    def deposit(self, n):
        # Validate before changing state, so a failed deposit leaves the jar untouched
        if n < 0:
            raise ValueError("Cannot deposit a negative number of cookies")
        if self._size + n > self._capacity:
            raise ValueError("Exceeds capacity")
        self._size += n

    def withdraw(self, n):
        if n < 0:
            raise ValueError("Cannot withdraw a negative number of cookies")
        if n > self._size:
            raise ValueError("Not enough cookies")
        self._size -= n

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size
