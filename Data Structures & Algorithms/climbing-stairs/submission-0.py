class Solution:
    def climbStairs(self, n: int) -> int:
        o, t = 1, 1
        
        for i in range(n - 1):
            tmp = o 
            o = o + t
            t = tmp 
        
        return o