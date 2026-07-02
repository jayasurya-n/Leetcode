from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        m,n = len(grid),len(grid[0])

        init = 1 if grid[0][0]==0 else 2
        pq = [(init,0,0)]
        dist = [[-1]*n for _ in range(m)]
        dist[0][0] = init

        while pq:
            d,i,j = heapq.heappop(pq)
            if(i==m-1 and j==n-1):
                if(d<=health):
                    return True
                return False

            for di,dj in [(0,1),(1,0),(0,-1),(-1,0)]:
                ni,nj = i+di,j+dj
                if(0<=ni<m and 0<=nj<n and 
                   (dist[ni][nj]==-1 or grid[ni][nj]+d>dist[ni][nj])):
                    dist[ni][nj] = grid[ni][nj]+d
                    heapq.heappush(pq,(dist[ni][nj],ni,nj))

# time complexity: O(mnlogmn)
# space complexity: O(mn)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))