# OOP basics
class Person:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return f"I am {self.name}"
p = Person("Alice")
print(p.speak())
