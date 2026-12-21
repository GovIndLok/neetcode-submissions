class MedianFinder:

    def __init__(self):
        self.heap_small = []
        self.heap_large = []

    def addNum(self, num: int) -> None:
        if len(self.heap_large) > 0 and num > self.heap_large[0]:
            heapq.heappush(self.heap_large, num)
        else:
            heapq.heappush_max(self.heap_small, num)
        
        if abs(len(self.heap_large) - len(self.heap_small)) > 1:
            if len(self.heap_large) > len(self.heap_small):
                heapq.heappush_max(self.heap_small, heapq.heappop(self.heap_large))
            else:
                heapq.heappush(self.heap_large, heapq.heappop_max(self.heap_small))

    def findMedian(self) -> float:
        if len(self.heap_large) > len(self.heap_small):
            return self.heap_large[0]
        elif len(self.heap_small) > len(self.heap_large):
            return self.heap_small[0]
        else:
            return (self.heap_large[0] + self.heap_small[0]) / 2