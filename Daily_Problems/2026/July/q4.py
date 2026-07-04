from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))


class Solution:
    def minScore(self, n: int, roads: List[List[int]]) -> int:
        def findParent(u):
            if(u==parent[u]):
                return u
            
            parent[u] = findParent(parent[u])
            return parent[u]
        
        def union(u,v):
            ru = findParent(u)
            rv = findParent(v)
        
            if(rv==ru):
                return False
        
            if(size[ru]>=size[rv]):
                size[ru]+=size[rv]
                parent[rv] = ru
            else:
                size[rv]+=size[ru]
                parent[ru] = rv
                
            return True
            
        
        parent = list(range(n))
        size = [1]*n
        score = [float('inf')]*n

        for u,v,w in roads:
            union(u-1,v-1,w)
        
        return score[findParent(0)]

        # adj = [[] for _ in range(n)]
        # for u,v,d in roads:
        #     adj[u-1].append((v-1,d))
        #     adj[v-1].append((u-1,d))

        # def dfs(u):
        #     visited[u] = True
        #     mini = float('inf')
        #     for v,w in adj[u]:
        #         if(visited[v]):
        #             mini = min(mini,w)
        #             continue
        #         mini = min(mini,w,dfs(v))
        #     return mini

        # visited = [False]*n
        # return dfs(0)

# time complexity: O(v+e),O(v)
# space complexity: O(v+e),O(v+e)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))