class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        candidates = [
            t for t in triplets if (
                t[0] <= target[0] and t[1] <= target[1] and t[2] <= target[2]
                )
            ]
        a, b, c = False, False, False
        for ai, bi, ci in candidates:
            if ai == target[0]:
                a = True
            if bi == target[1]:
                b = True
            if ci == target[2]:
                c = True
            if a and b and c:
                break
        return a and b and c