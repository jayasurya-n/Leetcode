from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        n = len(nums)
        gcdPrefix = [0]*n
        mx = 0

        for i in range(n):
            mx = max(mx,nums[i])
            gcdPrefix[i] = math.gcd(mx,nums[i])
        
        gcdPrefix.sort()
        ans = 0 
        for i in range(n//2):
            ans+=math.gcd(gcdPrefix[i],gcdPrefix[n-1-i])
        
        return ans

# time complexity: O(nlogm)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))