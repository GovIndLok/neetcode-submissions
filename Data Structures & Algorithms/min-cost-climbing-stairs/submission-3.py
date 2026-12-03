class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        prev, two_prev = 0, 0

        for i in range(len(cost)):
            tmp = cost[i] + min(two_prev, prev)
            two_prev = prev
            prev = tmp
        
        return min(two_prev, prev)