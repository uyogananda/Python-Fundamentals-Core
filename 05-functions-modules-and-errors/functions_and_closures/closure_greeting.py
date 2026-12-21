def greeting(greet):
    def say_hello(name):
        print(greet, name)

    return say_hello


hello = greeting("Hello")

hello("Rahul")
hello("John")

def multiplier(number):
    def multiply(value):
        return value * number

    return multiply


double = multiplier(2)
triple = multiplier(3)
quadruple = multiplier(4)

print(double(5))
print(triple(5))
print(quadruple(5))