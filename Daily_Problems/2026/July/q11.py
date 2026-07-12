from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def countCompleteComponents(self, n: int, edges: List[List[int]]) -> int:
        
        def findParent(u):
            if(u==parent[u]):
                return u
            
            parent[u] = findParent(parent[u])
            return parent[u]


        def union(u,v):
            ru = findParent(u)
            rv = findParent(v)      

            if(ru==rv):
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

        degree = [0]*n
        for u,v in edges:
            degree[u]+=1
            degree[v]+=1
            union(u,v)
        
        nodes = [(findParent(i),i) for i in range(n)]
        nodes.sort() 

        ans = i = 0
        ok  = True
        curr = nodes[0][0]
        while i<n:
            while(i<n and nodes[i][0]==curr):
                if(degree[nodes[i][1]]!=size[curr]-1):
                    ok = False
                i+=1
            
            if(ok):
                ans+=1
            ok = True
            if(i<n):
                curr = nodes[i][0]
        
        return ans

# time complexity: O(nlogn)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))