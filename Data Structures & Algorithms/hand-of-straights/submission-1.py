class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        n = len(hand)
        if n % groupSize != 0:
            return False
        hand.sort()
        storage = defaultdict(list)
        for n in hand:
            g_len = 0
            if n-1 in storage and storage[n-1][0] < groupSize:
                g_len += heapq.heappop(storage[n-1])
                if not storage[n-1]:
                    del storage[n-1]
            #print(f"adding {1+g_len} to storage[{n}]")
            heapq.heappush(storage[n], 1 + g_len)
        #print(storage)
        return all(x == groupSize for x in storage[n] for n in storage)
        """
        [1, 2, 2, 3, 3, 4, 4, 5]
        1: [1]
        2: [2], 1 is removed
        2: [2, 1]
        3: [2], 2: [2]
        3: [2, 3], 2 is removed
        4: [3], 3: [3]
        4: [3, 4], 3 is removed
        5: [4], 4: [4]
        """