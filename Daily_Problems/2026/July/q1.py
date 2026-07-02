from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def maximumSafenessFactor(self, grid: List[List[int]]) -> int:
        m,n = len(grid),len(grid[0])
        q = deque([])

        mhd = [[-1]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if(grid[i][j]==1):
                    q.append((i,j))
                    mhd[i][j] = 0
        
        while q:
            i,j = q.popleft()
            for di,dj in [(0,1),(1,0),(0,-1),(-1,0)]:
                ni,nj = i+di,j+dj
                if(0<=ni<n and 0<=nj<m and mhd[ni][nj]==-1):
                    mhd[ni][nj] = 1+mhd[i][j]
                    q.append((ni,nj))
        
        pq = [(-mhd[0][0],0,0)]
        d = [[-1]*n for _ in range(m)]

        while pq:
            currmaxSafe,i,j = heapq.heappop(pq)
            d[i][j] = -currmaxSafe

            if(i==m-1 and j==n-1):
                return -currmaxSafe

            for di,dj in [(0,1),(1,0),(0,-1),(-1,0)]:
                ni,nj = i+di,j+dj
                if(0<=ni<n and 0<=nj<m):
                    mini = min(-currmaxSafe,mhd[ni][nj])
                    if(d[ni][nj]==-1 or mini>d[ni][nj]):
                        d[ni][nj] = mini
                        heapq.heappush(pq,(-mini,ni,nj))
        
        return -1

        # m,n = len(grid),len(grid[0])
        # q = deque([])

        # mhd = [[-1]*n for _ in range(m)]
        # for i in range(m):
        #     for j in range(n):
        #         if(grid[i][j]==1):
        #             q.append((i,j))
        #             mhd[i][j] = 0
        
        # while q:
        #     i,j = q.popleft()
        #     for di,dj in [(0,1),(1,0),(0,-1),(-1,0)]:
        #         ni,nj = i+di,j+dj
        #         if(0<=ni<n and 0<=nj<m and mhd[ni][nj]==-1):
        #             mhd[ni][nj] = 1+mhd[i][j]
        #             q.append((ni,nj))
        

        # def check(d):
        #     if(mhd[0][0]<d or mhd[m-1][n-1]<d):return False

        #     q = deque([(0,0)])
        #     visited = [[False]*n for _ in range(m)]
        #     visited[0][0] = True

        #     while q:
        #         i,j = q.popleft()
        #         if(i==m-1 and j==n-1):
        #             return True
                 
        #         for di,dj in [(0,1),(1,0),(0,-1),(-1,0)]:
        #             ni,nj = i+di,j+dj
        #             if(0<=ni<n and 0<=nj<m and not visited[ni][nj] and mhd[ni][nj]>=d):
        #                 visited[ni][nj] = True
        #                 q.append((ni,nj))
            
        #     return False

        # low,high = 0,m+n
        # while low<=high:
        #     mid = (low+high)//2
        #     if(check(mid)):
        #         low = mid+1
        #     else:
        #         high = mid-1
        
        # return high

# time complexity: O(n^2logn),O(n^2logn)
# space complexity: O(n^2),O(n^2)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))