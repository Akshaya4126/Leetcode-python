class Solution:
    def minDepth(self, root):
        if root == None:
            return 0

        if root.left == None:
            return 1 + self.minDepth(root.right)

        if root.right == None:
            return 1 + self.minDepth(root.left)

        left = self.minDepth(root.left)
        right = self.minDepth(root.right)

        return 1 + min(left, right)
        