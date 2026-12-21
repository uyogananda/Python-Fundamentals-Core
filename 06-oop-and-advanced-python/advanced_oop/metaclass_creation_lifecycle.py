class Meta(type):

    def __new__(mcls, name, bases, namespace):

        print("1. Creating class")
        print("Metaclass:", mcls)
        print("Class name:", name)
        print("Bases:", bases)
        print("Namespace:", namespace)

        return super().__new__(
            mcls,
            name,
            bases,
            namespace
        )


    def __init__(cls, name, bases, namespace):

        print("2. Initializing class")
        print("Created class:", cls)

        super().__init__(
            name,
            bases,
            namespace
        )


    def __call__(cls, *args, **kwargs):

        print("3. Creating object")
        print("Class:", cls)
        print("Arguments:", args)
        print("Keyword arguments:", kwargs)

        return super().__call__(
            *args,
            **kwargs
        )

class Person(metaclass=Meta):

    def __init__(self, name):
        self.name = name
p = Person("John")
print(p.name)
