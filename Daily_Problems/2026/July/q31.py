from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def minimumPushes(self, word: str) -> int:
        freq = [0]*26
        for ch in word:
            freq[ord(ch)-97]+=1

        freq.sort(reverse=True)
        ans = 0
        for i,f in enumerate(freq):
            ans+=f*(1+(i//8))
        return ans

# time complexity: O(nlogm)
# space complexity: O(m)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))