def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

@my_decorator
def greet():
    print("Hi")

greet()

#with args

def decorator(func):
    def wrapper(*args,**kwargs):
        print("Before Decorater")
        result = func(*args,**kwargs)
    
        print("After Decarator")

        return result
    return wrapper
def add(multi):
    def ad(*args,**kwargs):
        print("adding")
        result=multi(*args,**kwargs)
        print("Adding completed")
        return result
    return ad


@decorator
@add

    
def fun(name = "Yoga",age = '22'):
    print(name,age)

fun()

def multi(a,b):
    return a*b
print(multi(8,9))


#inside class

def decorator(func):
    def wrapper(self):
        print("Wrapping ")
        func(self)
        return func
    return wrapper
class Student :
    @decorator
    def info(self):
        print("Student info in the class :")


@decorator
def func(a):
    return a

print(func(7)) 

s=Student()
s.info()


#times