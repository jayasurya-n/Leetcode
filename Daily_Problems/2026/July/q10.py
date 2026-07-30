from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[int]:
        n = len(nums)
        sortedGraph = [(nums[i],i) for i in range(n)]
        sortedGraph.sort()

        pos_map = [-1]*n
        for i in range(n):
            pos_map[sortedGraph[i][1]] = i

        m = math.ceil(math.log(n,2))
        up = [[-1]*(m+1) for _ in range(n)] 

        j = 0
        for i in range(n):
            while j<n and sortedGraph[j][0]-sortedGraph[i][0]<=maxDiff:
                j+=1
            up[i][0] = j-1

        for jump in range(1,m+1):
            for i in range(n):
                if(up[i][jump-1]!=-1):
                    up[i][jump] = up[up[i][jump-1]][jump-1]


        def distance(u,v):
            u = pos_map[u]
            v = pos_map[v]

            if(u==v):
                return 0
            
            if(u>v):
                u,v = v,u

            ans = 0
            for jump in range(m,-1,-1):
                if(up[u][jump]!=-1 and up[u][jump]<v):
                    u = up[u][jump]
                    ans+=(1<<jump)
                    
            if(up[u][0]>=v):
                return ans+1
            return -1           

        ans = []
        for u,v in queries:
            ans.append(distance(u,v))
        return ans
        
# time complexity: O(nlogn+qlogn)
# space complexity: O(nlogn)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))