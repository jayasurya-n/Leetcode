from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def uniqueXorTriplets(self, nums: List[int]) -> int:
        n = len(nums)
        m = 1
        while m<=max(nums):
            m<<=1

        two = [False]*m
        for i in range(n):
            for j in range(n):
                two[nums[i]^nums[j]] = True

        ans = [False]*m
        for k in range(n):
            for p in range(m):
                if(not two[p]):
                    continue
                ans[nums[k]^p] = True

        return sum([1 if ans[i] else 0 for i in range(m)])

        # n = len(nums)
        # hash = set()

        # for i in range(n):
        #     for j in range(n):
        #         hash.add(nums[i]^nums[j])

        # ans = set()
        # for k in range(n):
        #     for val in hash:
        #         ans.add(nums[k]^val)

        # return len(ans)

# time complexity: O(n^2+nm),O(n^2+nm)
# space complexity: O(m),O(m)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))