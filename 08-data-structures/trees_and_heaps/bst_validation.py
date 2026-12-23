class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def is_valid_bst(root, minimum=float("-inf"), maximum=float("inf")):
    if root is None:
        return True

    if root.value <= minimum or root.value >= maximum:
        return False

    return (
        is_valid_bst(root.left, minimum, root.value)
        and
        is_valid_bst(root.right, root.value, maximum)
    )


# Create a valid BST
root = TreeNode(10)

root.left = TreeNode(5)
root.right = TreeNode(15)

root.left.left = TreeNode(2)
root.left.right = TreeNode(7)

root.right.right = TreeNode(20)


print(is_valid_bst(root))