class Solution:
    def uniquePaths(self, m: int, n: int) -> int:        
        hash = [[0] * n for i in range(m)]
        hash[m - 1][n - 1] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                if i + 1 < m:
                    hash[i][j] += hash[i + 1][j]
                
                if j + 1 < n:
                    hash[i][j] += hash[i][j + 1]
                

        return hash[0][0]