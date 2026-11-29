# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans = []
        que = collections.deque()
        que.append(root)

        while que:
            len_que = len(que)
            lvl = []
            for i in range(len_que):
                node = que.popleft()
                if node:
                    lvl.append(node.val)
                    que.append(node.left)
                    que.append(node.right)
            
            if lvl:
                ans.append(lvl)

        return ans