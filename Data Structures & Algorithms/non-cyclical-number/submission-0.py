class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()
        
        
        while n not in visit:
            visit.add(n)
            n = self.sumofsq(n)

            if n == 1:
                return True 

        return False
    
    def sumofsq(self, n):
        output = 0

        while n:
            dig = (n % 10)**2
            output += dig
            n = n // 10
        return output
