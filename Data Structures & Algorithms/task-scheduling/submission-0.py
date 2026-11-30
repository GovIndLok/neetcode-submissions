class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        count = Counter(tasks)
        maxHeap = [cnt for cnt in count.values()]
        heapq.heapify_max(maxHeap)

        time = 0
        que = deque()

        while maxHeap or que:
            time += 1
            
            if maxHeap:
                cnt = heapq.heappop_max(maxHeap) - 1
                if cnt:
                    que.append([cnt, time + n])
                
            if que and que[0][1] == time:
                heapq.heappush_max(maxHeap, que.popleft()[0])
        
        return time