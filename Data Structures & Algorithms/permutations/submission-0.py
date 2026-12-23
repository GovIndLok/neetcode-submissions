class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []

        def backtrack(tempL, n):
            if not n :
                ans.append(tempL.copy())
            
            for num in list(n):
                n.remove(num)
                tempL.append(num)
                backtrack(tempL, n)
                tempL.pop()
                n.add(num)

        backtrack([], set(nums))
        return ans