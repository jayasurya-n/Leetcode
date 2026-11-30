from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        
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

        ans = []
        for x,y in requests:
            px = findParent(x)
            py = findParent(y)

            ok = True
            if(px!=py): 
                for u,v in restrictions:
                    pu = findParent(u)
                    pv = findParent(v)

                    if((px==pu and py==pv) or (px==pv and py==pu)):
                        ok = False
                        break

            ans.append(ok)
            if(ok):
                union(px,py)

        return ans

# time complexity: O(n+q*m)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))