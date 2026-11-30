from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def checkOverlap(self, radius: int, xCenter: int, yCenter: int, x1: int, y1: int, x2: int, y2: int) -> bool:
        def insideCricle(x,y):
            return (xCenter-x)**2+(yCenter-y)**2<=radius**2

        if(insideCricle(x1,y1) or insideCricle(x2,y2) or
           insideCricle(x1,y2) or insideCricle(x2,y1) or
           (x2<=xCenter<=x2+radius and y1<=yCenter<=y2) or
           (x1>=xCenter>=x1-radius and y1<=yCenter<=y2) or
           (y2<=yCenter<=y2+radius and x1<=xCenter<=x2) or
           (y1>=yCenter>=y1-radius and x1<=xCenter<=x2) or
           (x1<=xCenter<=x2) and (y1<=yCenter<=y2)):
            return True
        
        return False

# time complexity: O(1)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))