# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(root):
            if not root:
                return True
            
            left, right = dfs(root.left), dfs(root.right)

            if not left or not right:
                return False
            
            if left and right and abs(right-left) <= 1:
                return 1 + max(left, right)
        return True if dfs(root) else False