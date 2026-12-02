class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans = max(nums)
        curMin, curMax = 1, 1
        for i in range(len(nums)):
            tmp = curMax * nums[i]
            curMax  = max(tmp, nums[i] * curMin, nums[i])
            curMin  = min(tmp, nums[i] * curMin, nums[i])   

            ans = max(ans, curMax)
        
        return ans