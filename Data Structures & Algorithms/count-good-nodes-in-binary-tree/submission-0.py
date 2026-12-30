# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.good = 0
        def dfs(root, maxSoFar):
            if not root: return

            if root.val >= maxSoFar:
                self.good += 1
                maxSoFar = root.val
            
            dfs(root.left, maxSoFar)
            dfs(root.right, maxSoFar)
        dfs(root, float('-inf'))
        return self.good
