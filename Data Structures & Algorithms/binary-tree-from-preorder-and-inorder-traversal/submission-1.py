
class Solution:
    def buildTree(self, preorder, inorder):

        # Value -> index in inorder
        inMap = {val: i for i, val in enumerate(inorder)}

        def construct(preStart, preEnd, inStart, inEnd):

            # Empty subtree
            if preStart >= preEnd:
                return None

            # First element in preorder is always the root
            rootVal = preorder[preStart]
            root = TreeNode(rootVal)

            # Find root in inorder
            inRoot = inMap[rootVal]

            # Number of nodes in the left subtree
            leftSize = inRoot - inStart

            # Build left subtree
            root.left = construct(
                preStart + 1,
                preStart + 1 + leftSize,
                inStart,
                inRoot
            )

            # Build right subtree
            root.right = construct(
                preStart + 1 + leftSize,
                preEnd,
                inRoot + 1,
                inEnd
            )

            return root

        return construct(0, len(preorder), 0, len(inorder))
