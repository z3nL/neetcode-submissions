class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        a, b, c = False, False, False
        for ai, bi, ci in triplets:
            if ai > target[0] or bi > target[1] or ci > target[2]:
                continue 
            if ai == target[0]:
                a = True
            if bi == target[1]:
                b = True
            if ci == target[2]:
                c = True
            if a and b and c:
                return True
        return a and b and c