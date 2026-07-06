from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: [x[0],-x[1]])
        ans = 0
        pend = -1

        for start,end in intervals:
            if(end>pend):
                ans+=1
            pend = max(pend,end)
        
        return ans
    
        # intervals.sort()
        # ans = 0
        # pstart = pend = -1

        # for start,end in  intervals:
        #     if(end<=pend):
        #         ans+=1
        #     elif(pstart==start and end>pend):
        #         pend = end
        #         ans+=1
        #     else:
        #         pstart,pend = start,end
        
        # return len(intervals)-ans

# time complexity: O(nlogn),O(nlogn)
# space complexity: O(n),O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))