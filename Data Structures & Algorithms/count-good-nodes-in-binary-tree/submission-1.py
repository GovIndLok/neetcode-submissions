# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs_good(node, curr_max):
            if not node:
                return 0
            
            ans = 0
            if node.val >= curr_max:
                ans += 1
                curr_max = node.val
            
            ans += dfs_good(node.left, curr_max)
            ans += dfs_good(node.right, curr_max)
            return ans

        return dfs_good(root, -101)