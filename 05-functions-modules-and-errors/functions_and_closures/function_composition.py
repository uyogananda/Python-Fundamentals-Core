def compose(f, g):
    def composed(x):
        return f(g(x))

    return composed

def double(x):
    return x * 2

def add_three(x):
    return x + 3

pipeline = compose(add_three, double)

print(pipeline(5))