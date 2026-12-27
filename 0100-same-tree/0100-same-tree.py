# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # #recursive DFS
        # if p is None and q is None:
        #     return True
        # if p is None or q is None:
        #     return False
        # if p.val!=q.val:
        #     return False
        # l = self.isSameTree(p.left,q.left)
        # r = self.isSameTree(p.right,q.right)
        # return l and r

        #Now , the BFS approach

        q = deque([(p,q)])

        while q:
            a , b = q.popleft()
            if not a and not b:
                continue
            
            if not a or not b or (a.val!= b.val):
                return False
            
            q.append((a.left,b.left))
            q.append((a.right,b.right))
         
        return True