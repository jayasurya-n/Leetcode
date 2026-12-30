from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        distinct  = set()
        duplicate  = set()

        for word in arr:
            if word in duplicate:
                continue

            if word in distinct:
                distinct.remove(word)
                duplicate.add(word)
            else:
                distinct.add(word)

        for word in arr:
            if word in distinct:
                k-=1

            if(k==0):
                return word

        return ""

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))