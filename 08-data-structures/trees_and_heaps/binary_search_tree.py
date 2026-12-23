class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BST:

    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, root, value):
        if root is None:
            return TreeNode(value)

        if value < root.value:
            root.left = self._insert(root.left, value)

        elif value > root.value:
            root.right = self._insert(root.right, value)

        return root

    def search(self, value):
        current = self.root

        while current:
            if value == current.value:
                return True

            if value < current.value:
                current = current.left
            else:
                current = current.right

        return False

    def delete(self, value):
        self.root = self._delete(self.root, value)

    def _delete(self, root, value):
        if root is None:
            return None

        if value < root.value:
            root.left = self._delete(root.left, value)

        elif value > root.value:
            root.right = self._delete(root.right, value)

        else:
            # No left child
            if root.left is None:
                return root.right

            # No right child
            if root.right is None:
                return root.left

            # Two children
            successor = self._minimum(root.right)

            root.value = successor.value

            root.right = self._delete(
                root.right,
                successor.value
            )

        return root

    def _minimum(self, root):
        current = root

        while current.left:
            current = current.left

        return current

    def inorder(self):
        self._inorder(self.root)

    def _inorder(self, root):
        if root is None:
            return

        self._inorder(root.left)
        print(root.value, end=" ")
        self._inorder(root.right)


# Example
bst = BST()

for value in [10, 5, 15, 2, 7, 20]:
    bst.insert(value)

print("Inorder:")
bst.inorder()

print("\nSearch 7:", bst.search(7))
print("Search 100:", bst.search(100))

bst.delete(15)

print("After deleting 15:")
bst.inorder()