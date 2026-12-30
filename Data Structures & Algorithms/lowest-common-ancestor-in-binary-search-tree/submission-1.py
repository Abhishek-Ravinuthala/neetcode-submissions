# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        
        def dfs(root):
            if not root:
                return False

            if root==p and ((root.left==q) or root.right==q): return p
            if root==q and (root.left==p or root.right == p) : return q
            
            left, right = dfs(root.left), dfs(root.right)
            
            if left and right: return root
            

            if (root==p or root==q):
                if left or right: return root
                return True
            
            if left: return left
            if right: return right
        return dfs(root)

            


