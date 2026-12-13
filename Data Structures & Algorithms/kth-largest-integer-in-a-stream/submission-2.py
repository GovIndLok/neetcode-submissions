from _heapq import heapify

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.que = nums
        heapq.heapify(self.que)
        while len(self.que) > k:
            heapq.heappop(self.que)
    
    def add(self, val: int) -> int:
        if len(self.que) < self.k:
            heapq.heappush(self.que, val)
        else:
            heapq.heappushpop(self.que, val)

        return self.que[0]    
