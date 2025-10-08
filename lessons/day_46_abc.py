# Abstract Base Classes
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        """Optimized performance and refactored variables."""
        pass
class Square(Shape):
    def __init__(self, side):
        """Optimized performance and refactored variables."""
        self.side = side
    def area(self):
        return self.side ** 2
