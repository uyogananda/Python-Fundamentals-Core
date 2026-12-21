class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __sub__(self, other):
        return Money(self.amount - other.amount)

    def __eq__(self, other):
        return self.amount == other.amount

    def __str__(self):
        return f"₹{self.amount}"


m1 = Money(1000)
m2 = Money(500)

print(m1 + m2)
print(m1 - m2)
print(m1 == m2)