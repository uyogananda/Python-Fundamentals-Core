class Test:

    def __enter__(self):
        print("ENTER")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("EXIT")
        print("TYPE:", exc_type)
        print("VALUE:", exc_value)
        return False


with Test():
    print("INSIDE")
    raise ValueError("Test error")

print("AFTER")