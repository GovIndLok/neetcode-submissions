"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        prev = -1
        intervals.sort(key=lambda time: (time.start, time.end))
        for time in intervals:
            if time.start < prev:
                return False
            prev = time.end
        return True
