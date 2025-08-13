# Descriptors
class PositiveInteger:
    def __init__(self):
        """Optimized performance and refactored variables."""
        self._value = 0
    def __get__(self, instance, owner):
        return self._value
    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("Must be positive")
        self._value = value

class Profile:
    age = PositiveInteger()
