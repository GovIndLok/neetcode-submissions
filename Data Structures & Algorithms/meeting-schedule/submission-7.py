"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if intervals:
            prev = -1
        
        intervals.sort(key=lambda x: x.start)
        for time in intervals:
            if time.start < prev:
                return False
            prev = time.end
        return True
