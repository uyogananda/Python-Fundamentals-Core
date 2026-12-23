from collections import deque


customers = deque()


def add_customer(name):
    customers.append(name)
    print(name, "joined the queue")


def serve_customer():

    if not customers:
        print("No customers waiting")
        return

    customer = customers.popleft()
    print(customer, "is being served")


add_customer("Alice")
add_customer("Bob")
add_customer("Charlie")

print()

serve_customer()
serve_customer()

add_customer("David")

serve_customer()
serve_customer()