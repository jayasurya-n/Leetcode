from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        coordinates = []

        m,n = len(land), len(land[0])
        visited = [[False]*n for _ in range(m)]
        dir = [(0,1),(0,-1),(1,0),(-1,0)]

        def dfs(x,y,corner1,corner2):
            visited[x][y] = True
            if(corner1[0]>x or (corner1[0]==x and corner1[1]>y)):
                corner1[0],corner1[1] = x,y
                
            if(corner2[0]<x or (corner2[0]==x and corner2[1]<y)):
                corner2[0],corner2[1] = x,y

            for dx,dy in dir:
                nx,ny = x+dx,y+dy
                if(0<=nx<m and 0<=ny<n and not visited[nx][ny] and land[nx][ny]==1):
                    dfs(nx,ny,corner1,corner2)

        for x in range(m):
            for y in range(n):
                if(not visited[x][y] and land[x][y]==1):
                    corner1,corner2 = [x,y],[x,y]
                    dfs(x,y,corner1,corner2)
                    coordinates.append([corner1[0],corner1[1],corner2[0],corner2[1]])

        return coordinates
                
# time complexity: O(4mn)
# space complexity: O(mn)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))