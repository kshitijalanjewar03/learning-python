# Coroutines
def simple_coroutine():
    """Optimized performance and refactored variables."""
    print("Coroutine started")
    x = yield
    print(f"Received: {x}")

co = simple_coroutine()
next(co)
try:
    co.send(42)
except StopIteration:
    pass
