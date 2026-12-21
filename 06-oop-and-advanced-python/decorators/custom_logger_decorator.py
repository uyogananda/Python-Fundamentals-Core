from functools import wraps

def logger(function):

    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"Calling {function.__name__}")

        result = function(*args, **kwargs)

        print(f"Finished {function.__name__}")

        return result

    return wrapper

@logger
def add(a, b):
    return a + b

result = add(10, 20)
print(result)




import time
from functools import wraps

def timer(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        start = time.perf_counter()

        result = function(*args, **kwargs)

        end = time.perf_counter()

        print(f"{function.__name__} took {end - start:.6f} seconds")

        return result

    return wrapper
@timer
def calculate():
    total = 0

    for i in range(1_000_000):
        total += i

    return total
calculate()