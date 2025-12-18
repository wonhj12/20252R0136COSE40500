class TreeNode:
    """A node in a binary tree."""

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """
    A Binary Search Tree implementation.
    Maintains sorted order: left < parent < right
    """

    def __init__(self):
        self.root = None

    def insert(self, data):
        """Insert a new node with the given data."""
        if not self.root:
            self.root = TreeNode(data)
        else:
            self._insert_recursive(self.root, data)

    def _insert_recursive(self, node, data):
        """Helper method for recursive insertion."""
        if data < node.data:
            if node.left is None:
                node.left = TreeNode(data)
            else:
                self._insert_recursive(node.left, data)
        else:
            if node.right is None:
                node.right = TreeNode(data)
            else:
                self._insert_recursive(node.right, data)

    def search(self, data):
        """Search for a node with the given data."""
        return self._search_recursive(self.root, data)

    def _search_recursive(self, node, data):
        """Helper method for recursive search."""
        if node is None or node.data == data:
            return node is not None

        if data < node.data:
            return self._search_recursive(node.left, data)
        else:
            return self._search_recursive(node.right, data)

    def inorder_traversal(self):
        """Return inorder traversal (left, root, right)."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        """Helper method for inorder traversal."""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.data)
            self._inorder_recursive(node.right, result)

    def preorder_traversal(self):
        """Return preorder traversal (root, left, right)."""
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, node, result):
        """Helper method for preorder traversal."""
        if node:
            result.append(node.data)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)

    def postorder_traversal(self):
        """Return postorder traversal (left, right, root)."""
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, node, result):
        """Helper method for postorder traversal."""
        if node:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.data)


if __name__ == "__main__":
    # Example usage
    tree = BinaryTree()
    values = [50, 30, 70, 20, 40, 60, 80]

    for val in values:
        tree.insert(val)

    print(f"Inorder traversal: {tree.inorder_traversal()}")
    print(f"Preorder traversal: {tree.preorder_traversal()}")
    print(f"Postorder traversal: {tree.postorder_traversal()}")

    print(f"\nSearch 40: {tree.search(40)}")
    print(f"Search 100: {tree.search(100)}")
