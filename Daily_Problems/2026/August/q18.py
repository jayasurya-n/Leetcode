from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def largestInteger(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if(k==n):
            return max(nums)

        count = [0]*51
        for num in nums:
            count[num]+=1

        if(k==1):
            for i in range(50,-1,-1):
                if(count[i]==1):
                    return i

        ans = -1
        if(count[nums[-1]]==1):
            ans = max(ans,nums[-1])
        
        if(count[nums[0]]==1):
            ans = max(ans,nums[0])

        return ans

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))