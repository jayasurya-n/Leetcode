from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def remainingMethods(self, n: int, k: int, invocations: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(n)]

        for u,v in invocations:
            adj[u].append(v)

        suspicious = [False]*n
        def dfs(u):
            suspicious[u] = True
            for v in adj[u]:
                if(suspicious[v]==True):
                    continue
                dfs(v)
        dfs(k)

        for u,v in invocations:
            if(not suspicious[u] and suspicious[v]):
                return list(range(n))

        return [i for i in range(n) if not suspicious[i]]

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))