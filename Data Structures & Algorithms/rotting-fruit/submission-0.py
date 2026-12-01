class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        que = deque()
        fresh = 0
        len_row = len(grid)
        len_col = len(grid[0])

        for i in range(len_row):
            for j in range(len_col):
                if grid[i][j] == 2:
                    que.append([i,j])
                elif grid[i][j] == 1:
                    fresh += 1

        
        min = 0
        direct = [[0,1],[1,0],[-1,0],[0,-1]]
        while que and fresh > 0:
            
            for i in range(len(que)):
                row, col = que.popleft()
                
                for dir_row, dir_col in direct:
                    r, c = dir_row + row, dir_col + col

                    if (r < 0 or r == len_row or 
                    c < 0 or c == len_col or grid[r][c] != 1):
                        continue
                    
                    grid[r][c] = 2
                    que.append([r,c])
                    fresh -= 1
                
            min += 1

        return min if fresh == 0 else -1          
        