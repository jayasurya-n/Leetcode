from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        ans = []
        for l in range(2,10):
            for start in range(1,11-l):
                val = 0
                dig = start
                for i in range(l):
                    val = val*10 + dig
                    dig+=1
                
                if(low<=val<=high):
                    ans.append(val)
        return ans

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))