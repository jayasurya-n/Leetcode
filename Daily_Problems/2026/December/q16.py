from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        suffix = [1]*n
        prefix = [1]*n

        curr = 1
        for i in range(n-2,-1,-1):
            if(nums[i]<=nums[i+1]):
                curr+=1
            else:
                curr = 1
            suffix[i] = curr

        curr = 1
        for i in range(1,n):
            if(nums[i]>=nums[i-1]):
                curr+=1
            else:
                curr = 1
            prefix[i] = curr

        
        ans = 1
        for i in range(n):
            if(i-1>=0):
                ans = max(ans,prefix[i-1]+1)
            if(i+1<n):
                ans = max(ans,suffix[i+1]+1)
            if(1<=i<=n-2 and nums[i-1]<=nums[i+1]):
                ans = max(ans,prefix[i-1]+1+suffix[i+1]) 
        return ans

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        arr = lii()
        print(Solution().longestSubarray(arr))