# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        #Apply DFS towards both sides and calculate depth??? Im thinking thinking

        
        def height_check(node):
            if not node:
                return 0

            left = height_check(node.left)
            right = height_check(node.right)

            return 1 + max(left,right)
        

        if not root:
            return True
        

        left_h = height_check(root.left)
        right_h = height_check(root.right)

        left_b = self.isBalanced(root.left)
        right_b = self.isBalanced(root.right)

        if abs(left_h - right_h) <= 1 and left_b and right_b:
            return True
        
        return False
        

