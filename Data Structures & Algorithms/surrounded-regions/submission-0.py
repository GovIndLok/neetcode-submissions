class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        que = []

        def capture(x, y):
            
            if x < 0 or x > (m - 1) or y < 0 or y > (n - 1) or board[x][y] != "O":
                return 

            board[x][y] = "T"
            capture(x + 1, y)
            capture(x - 1, y)
            capture(x, y + 1)
            capture(x, y - 1)

    
        for r in range(m):
            for c in range(n):
                if (board[r][c] == "O" and (r in [0, m - 1] or c in [0, n - 1])):
                    capture(r,c)
        
        for r in range(m):
            for c in range(n):
                if (board[r][c] == "O"):
                    board[r][c] = "X"
        
        for r in range(m):
            for c in range(n):
                if (board[r][c] == "T"):
                    board[r][c] = "O"
        
