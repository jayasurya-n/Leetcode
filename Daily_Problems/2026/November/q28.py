from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        mx = max(factor for factor,_ in items)

        count = [0]*(mx+1)
        for factor,_ in items:
            count[factor]+=1

        for i in range(1,mx+1):
            if(count[i]>0):
                for j in range(2*i,mx+1,i):
                    count[i]+=count[j]

        items.sort(key=lambda x:x[1])
        mini = items[0][1]
        ans = 0
        for factor,price in items:
            if(price>2*mini):
                break
            take = min(count[factor]-1,budget//price)
            ans+=take*2
            budget-=take*price
            
        return ans+budget//mini

# time complexity: O(MlogM+nlogn)
# space complexity: O(M)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))