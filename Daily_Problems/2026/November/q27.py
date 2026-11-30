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
        freebies = [1]*n

        for i in range(n):
            fi = items[i][0]
            for j in range(n):
                fj = items[j][0]
                if(i!=j and fj%fi==0):
                    freebies[i]+=1

        # dp[x]: max no of copies for 'x' budget
        dp = [0]*(budget+1)
        for i in range(n):
            price = items[i][1]
            for cost in range(budget,price-1,-1):
                dp[cost] = max(dp[cost],dp[cost-price]+freebies[i])

        ans = 0
        mini = min(price for _,price in items)
        for cost in range(0,budget+1):
            ans = max(ans,dp[cost]+(budget-cost)//mini)
        return ans

# time complexity: O(n*n+budget*n)
# space complexity: O(budget)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))