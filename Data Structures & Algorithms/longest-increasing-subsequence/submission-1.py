class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        len_nums = len(nums)

        lis = [1] * len_nums
    
        for i in range(len_nums - 1, -1, -1):
            for j in range(i + 1, len_nums):

                if nums[i] < nums[j]:
                    lis[i] = max(lis[i], 1 + lis[j])
                
        
        return max(lis)
