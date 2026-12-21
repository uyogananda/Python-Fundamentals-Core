class IgnoreValueError:

    def __enter__(self):
        print("Entering context")

    def __exit__(self, exc_type, exc_value, traceback):

        if exc_type is ValueError:
            print("ValueError was suppressed")
            return True

        return False


with IgnoreValueError():
    print("Inside context")
    raise ValueError("Something went wrong")

print("Program continues")


class DoNotSuppress:

    def __enter__(self):
        print("Entering context")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exception:", exc_type)
        return False


with DoNotSuppress():
    print("Inside context")
    raise ValueError("Something went wrong")

print("This will not execute")