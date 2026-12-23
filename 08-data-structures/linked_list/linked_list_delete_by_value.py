class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:

    def __init__(self):
        self.head = None

    def insert_at_end(self, data):

        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def delete(self, value):

        if self.head is None:
            return

        # Deleting head
        if self.head.data == value:
            self.head = self.head.next
            return

        current = self.head

        while current.next:

            if current.next.data == value:
                current.next = current.next.next
                return

            current = current.next

    def display(self):

        current = self.head

        while current:
            print(current.data, end=" → ")
            current = current.next

        print("None")


ll = LinkedList()

for value in [10, 20, 30, 40]:
    ll.insert_at_end(value)

ll.display()

ll.delete(30)

ll.display()
