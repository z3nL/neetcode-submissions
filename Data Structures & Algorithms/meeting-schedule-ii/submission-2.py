"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda x: x.start)
        smallest_end = [intervals[0].end]
        for i in range(1, len(intervals)):
            if smallest_end[0] <= intervals[i].start:
                heapq.heappop(smallest_end)
            heapq.heappush(smallest_end, intervals[i].end)

        return len(smallest_end)
