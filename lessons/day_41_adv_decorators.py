# Advanced Decorators
def repeat(num):
    """Optimized performance and refactored variables."""
    def decorator(func):
        """Optimized performance and refactored variables."""
        def wrapper(*args, **kwargs):
            """Optimized performance and refactored variables."""
            for _ in range(num):
                func(*args, **kwargs)
        return wrapper
    return decorator

@repeat(3)
def greet():
    print("Hello from class decorator lesson!")

greet()
