class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        path = {i:[] for i in range(numCourses)}

        for crs, pre in prerequisites:
            path[crs].append(pre)
        
        visit, cycle = set(), set()
        ans = []
        def dfs(crs):
            if crs in visit:
                return True
            if crs in cycle:
                return False

            cycle.add(crs)
            for pre in path[crs]:
                if not dfs(pre): return False

            cycle.remove(crs)

            visit.add(crs)
            ans.append(crs)
            return True
        
        for cur in range(numCourses):
            if not dfs(cur): return []
        
        return ans