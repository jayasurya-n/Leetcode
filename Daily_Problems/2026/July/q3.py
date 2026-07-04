from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def findMaxPathScore(self, edges: List[List[int]], online: List[bool], k: int) -> int:
        n = len(online)
        adj = [[] for _ in range(n)]
        indegree = [0]*n

        for u,v,cost in edges:
            if(online[u] and online[v]):
                adj[u].append((v,cost))
                indegree[v]+=1

        q = deque([])
        for u in range(1,n):
            if(indegree[u]==0):
                q.append(u)
        
        while q:
            u = q.popleft()
            for v,_ in adj[u]:
                indegree[v]-=1
                if(indegree[v]==0):
                    q.append(v)
        
        
        def check(mid):
            dp = [-1]*n
            dp[0] = 0

            indegree1 = indegree[:]
            q = deque([0])
            while q:
                u = q.popleft()
                for v,cost in adj[u]:
                    indegree[v]-=1
                    if(indegree[v]==0):
                        q.append(v)

                    if(cost<mid or dp[u]==-1):
                        continue
                    if(dp[v]==-1):
                        dp[v] = dp[u]+cost
                    else:
                        dp[v] = min(dp[v],dp[u]+cost)
            
            if(dp[n-1]==-1):
                return False

            return dp[n-1]<=k

        low,high = 0,10**9
        while low<=high:
            mid = (low+high)//2
            if(check(mid)):
                low = mid+1
            else:
                high = mid-1
        return high

        # n = len(online)
        # adj = [[] for _ in range(n)]

        # for u,v,cost in edges:
        #     if(online[u] and online[v]):
        #         adj[u].append((v,cost))

        # def check(mid):
        #     # dijktra, min distance form 0 to n-1 should be less than k
        #     pq = [(0,0)]
        #     distance = [-1]*n
        #     distance[0] = 0

        #     while pq:
        #         d,u = heapq.heappop(pq)
        #         for v,cost in adj[u]:
        #             if(cost>=mid and (distance[v]==-1 or distance[v]>d+cost)):
        #                 distance[v] = d+cost
        #                 heapq.heappush(pq,(distance[v],v))
            
        #     if(distance[n-1]==-1):
        #         return False
            
        #     return distance[n-1]<=k


        # low,high = 0,10**9
        # while low<=high:
        #     mid = (low+high)//2
        #     if(check(mid)):
        #         low = mid+1
        #     else:
        #         high = mid-1
        # return high


# time complexity:  O((E+n)log10**9), O(E*logn*log10**9)
# space complexity: O(n), O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))