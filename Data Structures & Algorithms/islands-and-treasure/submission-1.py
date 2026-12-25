class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        len_r = len(grid)
        len_c = len(grid[0])
        visit = set()
        q = deque()
        
        def add_visit(r, c):
            if (r < 0 or r == len_r or c < 0 or c == len_c or (r, c) in visit or grid[r][c] == -1):
                return
            visit.add((r,c))
            q.append([r,c])
        for r in range(len_r):
            for c in range(len_c):
                if grid[r][c] == 0:
                    q.append([r,c])
                    visit.add((r,c))

        dist = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist
                add_visit(r + 1,c)
                add_visit(r - 1,c)
                add_visit(r,c + 1)
                add_visit(r,c - 1)
            dist += 1