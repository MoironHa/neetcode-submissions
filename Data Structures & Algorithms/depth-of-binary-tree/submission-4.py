# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        maxDepth = 0

        def dfs(node, curr):
            if not node:
                return
            nonlocal maxDepth
            maxDepth = max(maxDepth, curr)
            dfs(node.right, curr + 1)
            dfs(node.left, curr + 1)
        
        dfs(root, 1)
        return maxDepth