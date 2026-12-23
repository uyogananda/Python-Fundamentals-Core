class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def delete(self, position):

        if self.head is None:
            print("List is empty")
            return

        # Delete head
        if position == 0:
            self.head = self.head.next
            return

        current = self.head

        for _ in range(position - 1):

            if current.next is None:
                print("Invalid position")
                return

            current = current.next

        if current.next is None:
            print("Invalid position")
            return

        current.next = current.next.next

    def insert_at_end(self, value):

        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def display(self):

        current = self.head

        while current:
            print(current.data, end=" → ")
            current = current.next

        print("None")


ll = LinkedList()

for value in [10, 20, 30, 40]:
    ll.insert_at_end(value)

ll.delete(2)

ll.display()
