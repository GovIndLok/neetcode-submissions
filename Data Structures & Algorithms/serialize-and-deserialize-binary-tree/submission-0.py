# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return 'n'
        
        res = []
        que = deque([root])
        while que:
            node = que.popleft()
            if not node:
                res.append("n")
            else:
                res.append(str(node.val))
                que.append(node.left)
                que.append(node.right)
        
        return ",".join(res)
    
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        val = data.split(",")
        if val[0] == "n":
            return None
        
        root = TreeNode(int(val[0]))
        que = deque([root])
        ind = 1
        while que:
            node = que.popleft()
            if val[ind] != "n":
                node.left = TreeNode(int(val[ind]))
                que.append(node.left)
            ind += 1
            if val[ind] != "n":
                node.right = TreeNode(int(val[ind]))
                que.append(node.right)
            ind += 1
        
        return root