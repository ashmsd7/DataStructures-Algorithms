# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        count = 0
        ans = None
        def traverse(node):
            if not node:
                return 
            
            nonlocal count 
            nonlocal k , ans

            traverse(node.left)
            count+=1
            if count == k:
                ans = node.val
                return 
            traverse(node.right)
        
        traverse(root)
        return ans
        
        
        
        