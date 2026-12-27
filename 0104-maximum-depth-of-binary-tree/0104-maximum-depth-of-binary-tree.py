# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        depth = 0
        q = deque([root])
        if not root:
            return 0
        while q:
            size = len(q)
            for _ in range(size): #remove all nodes from that level 
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
                
            depth+=1

        return depth

        