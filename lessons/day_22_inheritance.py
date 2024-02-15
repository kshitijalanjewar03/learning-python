# Inheritance
class Animal:
    def make_sound(self):
        return "Generic Sound"
class Dog(Animal):
    def make_sound(self):
        return "Woof!"
d = Dog()
print("Dog sound:", d.make_sound())
