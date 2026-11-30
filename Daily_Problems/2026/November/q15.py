from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        n = len(arr)
        mod = 10**9+7
        ans = 0
        odd = even = 0

        for num in arr:
            if(num%2==0):
                even = (even+1)%mod
            else:
                odd,even = even,odd
                odd = (odd+1)%mod
            ans = (ans+odd)%mod
        return ans
        
# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))