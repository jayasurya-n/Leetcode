from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        BASE = 911382323
        MOD = 10**9+7

        hash = [0]*(n+1)
        power = [1]*(n+1)

        for i in range(1,n+1):
            hash[i] = (hash[i-1]*BASE + nums[i-1])%MOD
            power[i] = power[i-1]*BASE % MOD

        def check(length):
            count = defaultdict(int)
            for i in range(n-length+1):
                j = i+length-1
                hash_val = (hash[j+1]-hash[i]*power[length]%MOD+MOD)%MOD
                count[hash_val]+=1

            for val in count.values():
                if(val==1):
                    return True
            return False

        low,high = 1,n
        while low<=high:
            mid = (low+high)//2
            if(check(mid)):
                high = mid-1
            else:
                low = mid+1

        return low

# time complexity: O(nlogn)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))