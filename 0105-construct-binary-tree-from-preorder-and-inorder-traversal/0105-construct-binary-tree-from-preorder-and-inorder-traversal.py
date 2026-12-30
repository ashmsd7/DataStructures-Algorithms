# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:

        #derive the tree structure from given inorder and preorder travrsal values

        #inorder -> left root right
        #preorder -> root left right, so preorder will return first or root element always

        if not inorder or not preorder:
            return None
        
        root = TreeNode(preorder[0])

        k = inorder.index(root.val) #find index of the root and then split the array because its then left side and right side. we can recursively build trees again and swap the inorder and preorder values with sliced array, this will keep running it hits end and values are stored

        root.left = self.buildTree(preorder[1:k+1], inorder[:k]) #root is already sorted so thats why 1: and :k instead of :k+1

        root.right = self.buildTree(preorder[k+1:] , inorder[k+1:])

        return root

        #damn i solved it myself this time :)

        