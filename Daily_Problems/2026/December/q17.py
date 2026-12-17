from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = [(1,0)]*n

        for i in range(1,n):
            d = nums[i]-nums[i-1]

            if(d==prefix[i-1][1]):
                prefix[i] = [prefix[i-1][0]+1,d]
            else:
                prefix[i] = [2,d]

        ans = 0
        suffix = [(1,0)]*n
        for i in range(n-2,-1,-1):
            d = nums[i+1] - nums[i]

            if(d==suffix[i+1][1]):
                suffix[i] = [suffix[i+1][0]+1,d]
            else:
                suffix[i] = [2,d]

            ans = max(ans,suffix[i][0])

        if(ans==n):
            return n

        ans+=1

        for i in range(1,n-1):
            d = nums[i+1] - nums[i-1]

            if(d%2!=0):
                continue

            if(prefix[i-1][1]==d//2):
                ans = max(ans,prefix[i-1][0]+2)
            if(suffix[i+1][1]==d//2):
                ans = max(ans,suffix[i+1][0]+2)

            if(prefix[i-1][1]==d//2 and suffix[i+1][1]==d//2):
                ans = max(ans,prefix[i-1][0]+1+suffix[i+1][0])

        return ans

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))