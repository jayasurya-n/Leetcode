from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))


class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        component = [0]*n

        for i in range(1,n):
            if(nums[i]-nums[i-1]<=maxDiff):
                component[i] = component[i-1]
            else:
                component[i] = component[i-1]+1
        
        ans = []
        for u,v in queries:
            if(component[u]==component[v]):
                ans.append(True)
            else:
                ans.append(False)
        
        return ans

        # def findParent(u):
        #     if(u==parent[u]):
        #         return u
            
        #     parent[u] = findParent(parent[u])
        #     return parent[u]
        
        # def union(u,v):
        #     ru = findParent(u)
        #     rv = findParent(v)
        
        #     if(rv==ru):
        #         return False
        
        #     if(rank[ru]>rank[rv]):
        #         parent[rv] = ru
        #     elif(rank[rv]>rank[ru]):
        #         parent[ru] = rv
        #     else:
        #         rank[ru]+=1
        #         parent[rv] = ru
                
        #     return True
            
        
        # parent = list(range(n))
        # rank = [0]*n

        # prev = 0
        # for i in range(1,n):
        #     curr = i
        #     if(nums[curr]-nums[prev]<=maxDiff):
        #         union(curr,prev)
            
        #     prev = curr
        
        # ans = []
        # for u,v in queries:
        #     if(parent[u]==parent[v]):
        #         ans.append(True)
        #     else:
        #         ans.append(False)
        # return ans

# time complexity: O(n),O(n)
# space complexity: O(n),O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))