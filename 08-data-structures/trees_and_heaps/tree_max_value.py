class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


root = TreeNode(10)

root.left = TreeNode(5)
root.right = TreeNode(15)

root.left.left = TreeNode(2)
root.left.right = TreeNode(7)

root.right.right = TreeNode(20)


def find_max(root):
    if root is None:
        return float("-inf")

    left_max = find_max(root.left)
    right_max = find_max(root.right)

    return max(root.value, left_max, right_max)


print("Maximum:", find_max(root))