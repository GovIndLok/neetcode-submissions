class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        candidates.sort()

        def backtracking(comb, j, curr_sum):
            if curr_sum == target:
                ans.append(comb.copy())
                return
            if curr_sum > target or j == len(candidates):
                return
            
            comb.append(candidates[j])
            backtracking(comb, j+1, curr_sum + candidates[j])
            comb.pop()
            
            while j + 1 < len(candidates) and candidates[j] == candidates[j + 1]:
                j += 1    
            backtracking(comb, j+1, curr_sum)

        backtracking([], 0, 0)
        return ans
