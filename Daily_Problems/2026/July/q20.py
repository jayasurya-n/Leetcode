from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m,n = len(grid),len(grid[0])
        k%=m*n
        def reverse(start,end):
            while start<end:
                i1,j1 = start//n,start%n
                i2,j2 = end//n,end%n

                grid[i1][j1],grid[i2][j2] = grid[i2][j2],grid[i1][j1]
                start+=1
                end-=1
        
        reverse(0,m*n-1)
        reverse(0,k-1)
        reverse(k,m*n-1)
        return grid

        # m,n = len(grid),len(grid[0])
        # ans = [[0]*n for _ in range(m)]

        # for i in range(m):
        #     for j in range(n):
        #         val = i*n+j
        #         val+=k
        #         val%=m*n

        #         ni,nj = val//n,val%n
        #         ans[ni][nj] = grid[i][j]
        
        # return ans

# time complexity: O(mn),O(mn)
# space complexity: O(1),O(mn)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))