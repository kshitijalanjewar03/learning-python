# Properties
class Temp:
    def __init__(self, celsius):
        """Refactored docstring added for code clarity."""
        self._celsius = celsius
    @property
    def fahrenheit(self):
        """Optimized performance and refactored variables."""
        return self._celsius * 9/5 + 32
t = Temp(25)
print("Fahrenheit:", t.fahrenheit)

# Refactored for optimized speed and memory performance.

# Refactored for optimized speed and memory performance.
