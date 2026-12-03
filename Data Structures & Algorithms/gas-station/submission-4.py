class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        ans = 0 
        total = 0

        if sum(gas) < sum(cost):
            return -1

        for i in range(len(gas)):
            total = (gas[i] - cost[i]) + total

            if total < 0:
                ans = (i + 1)
                total = 0
        
        return ans