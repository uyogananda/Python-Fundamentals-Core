class Dog:
    def sound(self):
        print("Bow Bow")
class Cat:
    def sound(self):
        print("Meow Meowww")

animals =[ Dog(),Cat()]
for animal in animals:
        animal.sound()
