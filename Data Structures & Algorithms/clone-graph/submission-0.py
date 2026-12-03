"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        node_list = {}

        curr = node

        def dfs(n):
            if n is None:
                return None
            if n in node_list:
                return node_list[n]

            node_list[n] = Node(n.val)

            for neighbor in n.neighbors:  
                node_list[n].neighbors.append(dfs(neighbor))
            
            return node_list[n]

        return dfs(node)