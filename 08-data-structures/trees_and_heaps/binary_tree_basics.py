class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Create nodes
root = TreeNode(10)

root.left = TreeNode(5)
root.right = TreeNode(15)

print(root.value)
print(root.left.value)
print(root.right.value)


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


#              10
#             /  \
#            5    15
#           / \     \
#          2   7     20

root = TreeNode(10)

root.left = TreeNode(5)
root.right = TreeNode(15)

root.left.left = TreeNode(2)
root.left.right = TreeNode(7)

root.right.right = TreeNode(20)


print(root.value)
print(root.left.value)
print(root.right.value)
print(root.left.left.value)
print(root.left.right.value)
print(root.right.right.value)