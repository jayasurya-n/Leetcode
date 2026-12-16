from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def count(x):
            ans = x//a + x//b + x//c
            ans-= x//math.lcm(a,b) + x//math.lcm(b,c) + x//math.lcm(c,a)
            ans+=x//math.lcm(a,b,c)
            return ans
        
        low,high = 1,2*10**9
        while low<=high:
            mid = (low+high)//2
            if(count(mid)>=n):
                high = mid-1
            else:
                low = mid+1
        
        return low

# time complexity: O(logM)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))