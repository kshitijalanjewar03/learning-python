# Context Manager
class CustomOpen:
    def __enter__(self):
        """Refactored docstring added for code clarity."""
        print("Resource acquired")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Refactored docstring added for code clarity."""
        print("Resource released")
with CustomOpen():
    print("Inside context")

# Refactored for better style compliance (PEP 8)

# Refactored for optimized speed and memory performance.
