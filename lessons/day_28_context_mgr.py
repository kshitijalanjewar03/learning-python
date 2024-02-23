# Context Manager
class CustomOpen:
    def __enter__(self):
        print("Resource acquired")
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Resource released")
with CustomOpen():
    print("Inside context")
