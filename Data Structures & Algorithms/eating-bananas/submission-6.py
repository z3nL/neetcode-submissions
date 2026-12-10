class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def works(speed):
            t = 0
            for p in piles:
                t += (p + speed - 1) // speed
            return t <= h

        l, r = 1, max(piles)
        while l < r:
            m = (l+r)//2
            if works(m):
                r = m
            else:
                l = m + 1
        return l