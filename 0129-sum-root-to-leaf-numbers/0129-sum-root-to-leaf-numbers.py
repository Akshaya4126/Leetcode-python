class Solution:
    def sumNumbers(self, root):
        if root is None:
            return 0

        def dfs(node, total):
            if node is None:
                return 0

            total = total * 10 + node.val

            if node.left is None and node.right is None:
                return total

            return dfs(node.left, total) + dfs(node.right, total)

        return dfs(root, 0)