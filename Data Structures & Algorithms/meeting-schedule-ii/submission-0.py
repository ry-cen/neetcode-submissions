"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        startTimes = []
        endTimes = []
        for interval in intervals:
            startTimes.append(interval.start)
            endTimes.append(interval.end)

        startTimes.sort()
        endTimes.sort()

        startTimes = deque(startTimes)
        endTimes = deque(endTimes)

        res = 0
        curr = 0

        while startTimes and endTimes:
            if startTimes[0] < endTimes[0]:
                curr += 1
                startTimes.popleft()
            else:
                curr -= 1
                endTimes.popleft()

            res = max(res, curr)

        return res