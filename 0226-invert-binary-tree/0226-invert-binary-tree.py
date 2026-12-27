# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        # if not root:
        #     return None
        
        # left = root.left
        # right = root.right
        # root.left = right
        # root.right = left

        # self.invertTree(root.left)
        # self.invertTree(root.right)
        
        # return root

        #BFS approach -> every node swap their children and add them to the queue (Level order approach for BFS)

        if not root:
            return None
        
        queue = deque([root])

        while queue:
            node = queue.popleft()
            node.left , node.right = node.right , node.left
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            
        return root
        