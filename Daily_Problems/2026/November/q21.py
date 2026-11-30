from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        new_parent = parent[:]
        for i in range(1,n):
            par = parent[i]
            while par!=-1 and s[par]!=s[i]:
                par = parent[par]

            if(par!=-1):
                new_parent[i] = par

        adj = [[] for _ in range(n)]
        for i in range(1,n):
            adj[new_parent[i]].append(i)

        ans = [0]*n
        def dfs(u,ans):
            cnt = 1
            for v in adj[u]:
                cnt+=dfs(v,ans)
            ans[u] = cnt
            return cnt

        dfs(0,ans)
        return ans

# time complexity: O(nlogn)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))