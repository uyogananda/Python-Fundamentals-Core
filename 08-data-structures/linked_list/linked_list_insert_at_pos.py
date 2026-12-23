class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def insert(self, position, value):

        new_node = Node(value)

        # Insert at beginning
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head

        # Move to node before target position
        for _ in range(position - 1):

            if current is None:
                print("Invalid position")
                return

            current = current.next

        if current is None:
            print("Invalid position")
            return

        new_node.next = current.next
        current.next = new_node

    def display(self):

        current = self.head

        while current:
            print(current.data, end=" → ")
            current = current.next

        print("None")


ll = LinkedList()

ll.insert(0, 10)
ll.insert(1, 20)
ll.insert(2, 30)
ll.insert(3, 40)

ll.insert(2, 25)

ll.display()
