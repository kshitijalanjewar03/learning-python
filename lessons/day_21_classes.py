# OOP basics
class Person:
    def __init__(self, name):
        """Refactored docstring added for code clarity."""
        self.name = name
    def speak(self):
        return f"I am {self.name}"
p = Person("Alice")
print(p.speak())
