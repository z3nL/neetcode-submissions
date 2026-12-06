class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        intervals = {}
        for i, c in enumerate(s):
            if c not in intervals:
                intervals[c] = [i, i]
            else:
                intervals[c] = [intervals[c][0], i]
        res = sorted(intervals.values())

        i = 0
        while i < len(res)-1:
            si, ei = res[i] 
            sn, en = res[i+1]
            if ei >= sn:
                res[i] = [si, max(ei, en)] 
                res.pop(i+1)
            else:
                i += 1
                
        return [r-l+1 for l, r in res]