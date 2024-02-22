# Decorators
def log_decorator(func):
    def wrapper(*args, **kwargs):
        print("Calling function...")
        res = func(*args, **kwargs)
        print("Finished calling.")
        return res
    return wrapper
@log_decorator
def greet(name):
    print(f"Hello {name}")
greet("Kshitija")
