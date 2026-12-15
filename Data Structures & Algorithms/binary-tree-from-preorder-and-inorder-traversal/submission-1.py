# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        preind, inind = 0, 0
        len_pre = len(preorder)
        def dfs(lmt):
            nonlocal preind, inind
            if preind >= len_pre:
                return None
            if inorder[inind] == lmt:
                inind += 1
                return None
            
            root = TreeNode(preorder[preind])
            preind += 1
            root.left = dfs(root.val)
            root.right = dfs(lmt)
            return root
        
        return (dfs(float('inf')))