import heapq
from typing import List, Tuple, Optional

def astar(grid: List[List[int]], start: Tuple[int,int], target: Tuple[int,int]) -> Optional[List[Tuple[int,int]]]:
    rows, cols = len(grid), len(grid[0])
    def h(a,b): return abs(a[0]-b[0]) + abs(a[1]-b[1])  # Manhattan

    open_heap = []  # (f, g, r, c, parent)
    start_g = grid[start[0]][start[1]]
    heapq.heappush(open_heap, (start_g + h(start, target), start_g, start[0], start[1], None))
    seen = {}  # (r,c) -> (g, parent)

    while open_heap:
        f, g, r, c, parent = heapq.heappop(open_heap)
        if (r,c) in seen and g > seen[(r,c)][0]:
            continue
        seen[(r,c)] = (g, parent)
        if (r,c) == target:
            # reconstruct path
            path = []
            cur = (r,c)
            while cur is not None:
                path.append(cur)
                cur = seen[cur][1]
            return path[::-1]
        for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r+dr, c+dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] >= 0:
                ng = g + grid[nr][nc]
                if (nr,nc) not in seen or ng < seen[(nr,nc)][0]:
                    heapq.heappush(open_heap, (ng + h((nr,nc), target), ng, nr, nc, (r,c)))
    return None

# Example
if __name__ == "__main__":
    grid = [
        [1,1,1,1],
        [1,-1,5,1],  # -1 = blocked
        [1,1,1,1],
        [5,1,1,1]
    ]
    # convert -1 to blocked by setting negative weight
    start = (0,0)
    tgt = (3,3)
