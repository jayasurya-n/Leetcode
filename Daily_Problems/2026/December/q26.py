from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hash = defaultdict(int)
        for bulb in bulbs:
            hash[bulb]+=1

        ans = [bulb for bulb,val in hash.items() if val%2==1]
        return sorted(ans)

# time complexity: O(nlogn)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))