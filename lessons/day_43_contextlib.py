# Contextlib decorator
from contextlib import contextmanager

@contextmanager
def tag(name):
    """Optimized performance and refactored variables."""
    print(f"<{name}>")
    yield
    print(f"</{name}>")

with tag("h1"):
    print("Contextlib custom manager")

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
