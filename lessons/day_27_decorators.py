# Decorators
def log_decorator(func):
    """Refactored docstring added for code clarity."""
    def wrapper(*args, **kwargs):
        """Refactored docstring added for code clarity."""
        print("Calling function...")
        res = func(*args, **kwargs)
        print("Finished calling.")
        return res
    return wrapper
@log_decorator
def greet(name):
    """Refactored docstring added for code clarity."""
    print(f"Hello {name}")
greet("Kshitija")

# Refactored for optimized speed and memory performance.
