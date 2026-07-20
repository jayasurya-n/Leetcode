from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def gcdValues(self, nums: List[int], queries: List[int]) -> List[int]:
        m = max(nums)
        freq = defaultdict(int)
        for num in nums:
            freq[num]+=1

        gcdPairs = [0]*(m+1)
        for i in range(m,0,-1):
            cnt = 0
            for j in range(i,m+1,i):
                cnt+=freq[j]
            pairs = (cnt*(cnt-1))//2

            for j in range(2*i,m+1,i):
                pairs-=gcdPairs[j]
            
            gcdPairs[i] = pairs
        
        for i in range(1,m+1):
            gcdPairs[i] += gcdPairs[i-1]


        ans = []

        for q in queries:
            q+=1
            low,high = 0,m
            while low<=high:
                mid = (low+high)//2
                if(gcdPairs[mid]>=q):
                    high = mid-1
                else:
                    low = mid+1
            ans.append(low)
        return ans

# time complexity: O(nlogm+qlogm)
# space complexity: O(n+m)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))