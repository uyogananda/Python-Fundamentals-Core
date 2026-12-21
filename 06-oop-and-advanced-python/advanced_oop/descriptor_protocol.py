class Name:

    def __get__(self, instance, owner):

        print("GET called")

        if instance is None:
            return self

        return instance.__dict__.get("name")


    def __set__(self, instance, value):

        print("SET called")

        if not isinstance(value, str):
            raise TypeError("Name must be a string")

        instance.__dict__["name"] = value


class Person:

    name = Name()


p = Person()

p.name = "John"

print(p.name)