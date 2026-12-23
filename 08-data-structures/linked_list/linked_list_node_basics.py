class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


# Create nodes
node1 = Node(10)
node2 = Node(20)
node3 = Node(30)

# Connect nodes
node1.next = node2
node2.next = node3

# Display
current = node1

while current is not None:
    print(current.data, end=" → ")
    current = current.next

print("None")