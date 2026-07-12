from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        n = len(arr)
        if(n==0):return []

        ranks = [(arr[i],i) for i in range(n)]
        ranks.sort()

        prev = ranks[0][0]
        arr[ranks[0][1]] = rank = 1
        for i in range(1,n):
            if(ranks[i][0]!=prev):
                rank+=1
            arr[ranks[i][1]] = rank
            prev = ranks[i][0]
        
        return arr
    
# time complexity: O(nlogn)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))