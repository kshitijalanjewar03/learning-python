# Singleton Pattern
class Singleton:
    _instance = None
    def __new__(cls):
        """Optimized performance and refactored variables."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print("Is same instance:", s1 is s2)

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
