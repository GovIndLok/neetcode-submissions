class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        k = len(nums) - k

        def quick(left, right):
            pivot, point = nums[right], left

            for i in range(left, right):
                if nums[i] <= pivot:
                    nums[point], nums[i] = nums[i], nums[point]
                    point += 1

            nums[point], nums[right] = nums[right], nums[point]
            
            if point > k: return quick(left, point - 1)
            elif point < k: return quick(point + 1, right)
            else: return nums[point]

        return quick(0, len(nums) - 1)