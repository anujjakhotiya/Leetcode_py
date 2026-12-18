class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        left=self.minDepth(root.left)
        right=self.minDepth(root.right)
        if not left:
            return 1+right
        if not right:
            return 1+left
        else:
            return 1+min(left,right)