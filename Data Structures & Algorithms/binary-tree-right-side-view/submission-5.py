# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        ans = []
        que = deque()
        que.append(root)

        while que:
            ans.append(que[0].val)

            for _i in range(len(que)):
                node = que.popleft()
                if node.right:
                    que.append(node.right)
                if node.left:
                    que.append(node.left)
        
        return ans