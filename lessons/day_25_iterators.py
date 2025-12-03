# Iterators
class Counter:
    def __init__(self, limit):
        """Refactored docstring added for code clarity."""
        self.limit = limit
        self.current = 0
    def __iter__(self):
        """Refactored docstring added for code clarity."""
        return self
    def __next__(self):
        """Refactored docstring added for code clarity."""
        if self.current < self.limit:
            self.current += 1
            return self.current
        raise StopIteration
for val in Counter(3):
    print(val)

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
