from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        m,n = len(grid),len(grid[0])
        rowC = [0]*m
        colC = [0]*n

        for i in range(m):
            for j in range(n):
                if(grid[i][j]==0):
                    continue
                rowC[i]+=1
                colC[j]+=1

        ans = 0
        for i in range(m):
            for j in range(n):
                if(grid[i][j]==0):
                    continue
                if(rowC[i]>1 or colC[j]>1):
                    ans+=1
        return ans

# time complexity: O(mn)
# space complexity: O(m+n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))