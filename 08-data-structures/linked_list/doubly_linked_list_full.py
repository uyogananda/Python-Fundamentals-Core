class Node:

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:

    def __init__(self):
        self.head = None

    def insert(self, data):

        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node
        new_node.prev = current

    def search(self, value):

        current = self.head

        while current:

            if current.data == value:
                return True

            current = current.next

        return False

    def delete(self, value):

        current = self.head

        while current:

            if current.data == value:

                if current.prev:
                    current.prev.next = current.next

                else:
                    self.head = current.next

                if current.next:
                    current.next.prev = current.prev

                return

            current = current.next

    def display_forward(self):

        current = self.head

        while current:
            print(current.data, end=" ⇄ ")
            current = current.next

        print("None")

    def display_backward(self):

        if self.head is None:
            print("None")
            return

        current = self.head

        while current.next:
            current = current.next

        while current:

            print(current.data, end=" ⇄ ")
            current = current.prev

        print("None")


dll = DoublyLinkedList()

dll.insert(10)
dll.insert(20)
dll.insert(30)

dll.display_forward()
dll.display_backward()

print("Search 20:", dll.search(20))

dll.delete(20)

dll.display_forward()