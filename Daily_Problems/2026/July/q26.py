from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        return max(nums[-1]*nums[-2]*nums[-3],
                   nums[0]*nums[1]*nums[-1])
    
# time complexity: O(nlogn)
# space complexity: O(n)
if __name__ == "__main__":

    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))