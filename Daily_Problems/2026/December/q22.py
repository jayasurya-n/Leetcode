from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = [0]*26
        distinct = 0
        for ch in s:
            if(freq[ord(ch)-ord('a')]==0):
                distinct+=1
            freq[ord(ch)-ord('a')]+=1

        freq.sort()
        ans = 0
        for val in freq:
            if(distinct<=k):
                return ans
            if(val==0):
                continue
            ans+=val
            distinct-=1
        return ans

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))