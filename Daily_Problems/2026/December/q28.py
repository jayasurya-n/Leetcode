from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        prefix = [0]*(n+1)

        for i in range(n):
            if(lights[i]==0):
                continue
            l,r = max(0,i-lights[i]),min(n-1,i+lights[i])
            prefix[l]+=1
            prefix[r+1]-=1

        ans = cnt = 0
        for i in range(n):
            prefix[i]+=(prefix[i-1] if i>0 else 0)
            if(prefix[i]==0):
                cnt+=1
            else:
                ans+=(cnt+2)//3
                cnt = 0
        ans+=(cnt+2)//3

        return ans

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))