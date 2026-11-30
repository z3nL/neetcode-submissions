class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        dirs = [(-1,0), (0,-1), (0, 1), (1,0)]
        visited = {(0,0)}

        # max time at this point, i, j
        heap = [(grid[0][0], 0, 0)]
        while heap:
            time, i, j = heapq.heappop(heap)
            if i == n-1 and j == n-1:
                return time
            for dx, dy in dirs:
                ni, nj = i+dx, j+dy
                if not (0<=ni<n and 0<=nj<n and (ni,nj) not in visited):
                    continue
                updated_time = max(time, grid[ni][nj])
                heapq.heappush(heap, (updated_time, ni, nj))
                visited.add((ni, nj))