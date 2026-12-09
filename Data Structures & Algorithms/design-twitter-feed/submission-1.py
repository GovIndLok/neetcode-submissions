from _heapq import heapify
class Twitter:

    def __init__(self):
        self.followMap = defaultdict(set)       
        self.tweetMap = defaultdict(list)
        self.count = 0
    
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append((self.count, tweetId))
        self.count += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        users = self.followMap[userId] | {userId}
        heap = []

        for uid in users:
            tweets = self.tweetMap[uid]
            if tweets:
                idx = len(tweets) - 1
                count, tweet_id = tweets[idx]
                heapq.heappush_max(heap, (count, tweet_id, uid, idx))
        
        feed = []
        while heap and len(feed) < 10:
            _, tid, uid, idx = heapq.heappop_max(heap)
            feed.append(tid)
            if idx > 0:
                prev_id = idx - 1
                prev_count, prev_tid = self.tweetMap[uid][prev_id]
                heapq.heappush_max(heap, (prev_count, prev_tid, uid, prev_id))
        
        return feed
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)