# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def traverse(node):
            if not node:
                return False
            
            if valid(node, subRoot):
                return True
            
            return traverse(node.left) or traverse(node.right)

        
        def valid(node, subnode):
            if not node and not subnode:
                return True
            
            if node and subnode and node.val == subnode.val:
                return valid(node.left, subnode.left) and valid(node.right, subnode.right)

            return False

        if not root.left and not root.right:
            return valid(root,subRoot)
        return traverse(root.left) or traverse(root.right)           
