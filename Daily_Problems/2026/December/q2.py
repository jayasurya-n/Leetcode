from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        adj = [[] for _ in range(n)]
        for u,v in pairs:
            adj[u].append(v)        
            adj[v].append(u)

        def dfs(u,indices):
            visited[u] = True
            indices.append(u)
            for v in adj[u]:
                if(not visited[v]):
                    dfs(v,indices)

        ans = list(s)
        visited = [False]*n
        for u in range(n):
            indices = []
            if(not visited[u]):
                dfs(u,indices)
                indices.sort()

                chars = [s[ind] for ind in indices]
                chars.sort()
                for ind,ch in zip(indices, chars):
                    ans[ind] = ch
        return "".join(ans)

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))