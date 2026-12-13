from _heapq import heapify

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.que = []
        for num in nums:
            if len(self.que) < k:
                heapq.heappush(self.que, num)
            else:
                heapq.heappushpop(self.que, num)
    
    def add(self, val: int) -> int:
        if len(self.que) < self.k:
            heapq.heappush(self.que, val)
        else:
            heapq.heappushpop(self.que, val)

        return self.que[0]    
