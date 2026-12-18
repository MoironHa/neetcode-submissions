# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        Diameter = 0
        def dfs(node):
            nonlocal Diameter
            if not node:
                return 0
            

            left = dfs(node.left)
            right = dfs(node.right)

            Diameter = max(Diameter, left + right)

            return max(left + 1, right + 1)
        dfs(root)
        return Diameter