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
        res = 1
        smallest_end = [intervals[0].end]
        #print((i.start, i.end) for i in intervals)
        for i in range(1, len(intervals)):
            # new room?
            if smallest_end[0] > intervals[i].start:
                res += 1
            else:
                heapq.heappop(smallest_end)
            heapq.heappush(smallest_end, intervals[i].end)

        return res
