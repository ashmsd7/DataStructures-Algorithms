# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        #Apply DFS towards both sides and calculate depth??? Im thinking thinking

        
        # def height_check(node):
        #     if not node:
        #         return 0

        #     left = height_check(node.left)
        #     right = height_check(node.right)

        #     return 1 + max(left,right)
        

        # if not root:
        #     return True
        

        # left_h = height_check(root.left)
        # right_h = height_check(root.right)

        # left_b = self.isBalanced(root.left)
        # right_b = self.isBalanced(root.right)

        # if abs(left_h - right_h) <= 1 and left_b and right_b:
        #     return True
        
        # return False
        

        #the optimal approach would instead be to reduce the computation by doing a bottom up DFS / traversal instead, so we need not do an o(N) computation at every node instead just check its own neighbor nodes which would make it o(n) * o(1) -> o(N)
        
        #Notice height check is already implemented as bottom up, see the information flow.

        if not root:
            return True

        def height_check(node):
            if not node:
                return [True , 0]

            left , right = height_check(node.left) , height_check(node.right)
            balance_sub = left[0] and right[0] and (abs(left[1]-right[1])<=1)

            return [balance_sub , 1 + max(left[1],right[1])]
        
        return height_check(root)[0]
