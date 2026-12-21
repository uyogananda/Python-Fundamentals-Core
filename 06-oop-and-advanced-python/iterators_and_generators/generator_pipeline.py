def source():
    print("A")
    yield 1

    print("B")
    yield 2

    print("C")
    yield 3


def double(values):
    for value in values:
        print("D", value)
        yield value * 2


def filter_even(values):
    for value in values:
        print("E", value)

        if value % 2 == 0:
            yield value


pipeline = filter_even(double(source()))

print("START")

for value in pipeline:
    print("RESULT", value)

print("END")