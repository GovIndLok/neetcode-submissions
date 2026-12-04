class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        def bracktrack(i, subset):
            if i == len(nums):
                ans.append(subset[::])
                return

            subset.append(nums[i])
            bracktrack(i + 1, subset)
            subset.pop()

            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            
            bracktrack(i + 1, subset)
            
        bracktrack(0, [])

        return ans
            