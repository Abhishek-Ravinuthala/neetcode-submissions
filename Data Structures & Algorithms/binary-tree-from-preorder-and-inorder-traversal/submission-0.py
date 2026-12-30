# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        hashInorder = {}
        for i,n in enumerate(inorder):
            hashInorder[n] = i
        
        def construct(preStart, preEnd, inStart, inEnd):
            
            if preStart > preEnd or inStart > inEnd: return None

            val = preorder[preStart]
            root = TreeNode(val)
            num = hashInorder[val] - inStart

            root.left = construct(preStart+1, preStart+num, inStart, hashInorder[root.val]-1)

            root.right = construct(preStart+num+1, preEnd, hashInorder[root.val]+1, inEnd)

            return root
        return construct(0, len(preorder)-1, 0, len(inorder)-1)

            