# Context Manager
class CustomOpen:
    def __enter__(self):
        """Refactored docstring added for code clarity."""
        print("Resource acquired")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Resource released")
with CustomOpen():
    print("Inside context")
