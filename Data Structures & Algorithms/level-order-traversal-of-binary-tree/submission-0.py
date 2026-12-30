# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        output = []
        q = deque()
        if not root: return output
        q.append(root)
        while q:
            level = []
            for i in range(len(q)):
                root = q.popleft()
                level.append(root.val)
                if root.left: q.append(root.left)
                if root.right: q.append(root.right)
            output.append(level)
        return output  

        