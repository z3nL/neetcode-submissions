class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets = sorted(tickets)[::-1]

        dest = defaultdict(list)
        for s, d in tickets:
            dest[s].append(d)
        res = []

        stack = ["JFK"]
        while stack:
            cur = stack[-1]
            if dest[cur]:
                stack.append(dest[cur].pop())
            else:
                res.append(stack.pop())
                
        return res[::-1]