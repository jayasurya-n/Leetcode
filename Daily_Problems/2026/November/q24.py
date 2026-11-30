from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1
        for i in range(n):
            prod,_lcm,_gcd = 1,1,0
            for j in range(i,n):
                prod*=nums[j]
                _lcm = math.lcm(_lcm,nums[j])
                _gcd = math.gcd(_gcd,nums[j])
                if(prod==_lcm*_gcd):
                    ans = max(ans,j-i+1)
        return ans
    
# time complexity: O(n^2)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))