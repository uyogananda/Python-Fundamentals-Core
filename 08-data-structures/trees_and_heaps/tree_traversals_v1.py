class TreeNode:

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def preorder(node):

    if node is None:
        return

    print(node.data, end=" ")

    preorder(node.left)
    preorder(node.right)


def inorder(node):

    if node is None:
        return

    inorder(node.left)

    print(node.data, end=" ")

    inorder(node.right)


def postorder(node):

    if node is None:
        return

    postorder(node.left)
    postorder(node.right)

    print(node.data, end=" ")

root = TreeNode(10)

root.left = TreeNode(5)
root.right = TreeNode(20)

root.left.left = TreeNode(3)
root.left.right = TreeNode(7)

root.right.left = TreeNode(15)
root.right.right = TreeNode(30)


print("Pre Order :",preorder(root))

print("In Order :",inorder(root))
print("Post Order :",postorder(root))

