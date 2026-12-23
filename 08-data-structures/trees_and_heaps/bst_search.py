#recursive search

def search(root, target):

    if root is None:
        return None

    if target == root.data:
        return root

    if target < root.data:
        return search(root.left, target)

    return search(root.right, target)

#recursive insertion

