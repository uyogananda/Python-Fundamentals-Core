class DNode:

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:

    def __init__(self):
        self.head = None
        self.tail = None

    def insert_front(self, data):

        new_node = DNode(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def insert_end(self, data):

        new_node = DNode(data)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def display_forward(self):

        current = self.head

        while current is not None:
            print(current.data, end=" ")
            current = current.next

    def display_backward(self):

        current = self.tail

        while current is not None:
            print(current.data, end=" ")
            current = current.prev