class Person:
    def __init__(self, name):
        self._name = name

    # Getter
    @property
    def name(self):
        return self._name

    # Setter
    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")

        self._name = value

    # Deleter
    @name.deleter
    def name(self):
        print("Deleting name...")
        del self._name

person = Person("John")

# Getter
print(person.name)

# Setter
person.name = "Alice"

print(person.name)

# Deleter
del person.name