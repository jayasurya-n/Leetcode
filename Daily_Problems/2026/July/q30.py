from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def minimumPushes(self, word: str) -> int:
        ans = 0
        for i in range(len(word)):
            ans+=(i//8)+1
        return ans

        # cnt = len(word)
        # ans = min(cnt,8)
        # if(cnt>8):
        #     ans+=min(cnt-8,8)*2
        # if(cnt>16):
        #     ans+=min(cnt-16,8)*3
        # if(cnt>24):
        #     ans+=min(cnt-24,8)*4
        # return ans

# time complexity: O(n),O(n)
# space complexity: O(1),O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))