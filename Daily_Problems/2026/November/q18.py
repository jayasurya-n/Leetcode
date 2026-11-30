from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def minChanges(self, s: str) -> int:
        # curr = s[0]
        # ans = cnt = 0 
        # for i in range(len(s)):
        #     if(s[i]==curr):
        #         cnt+=1
        #     else:
        #         if(cnt%2==0):
        #             cnt = 1
        #             curr = s[i]
        #         else:
        #             cnt+=1
        #             ans+=1
        # return ans

        ans = 0
        for i in range(0,len(s),2):
            if(s[i]!=s[i+1]):
                ans+=1
        return ans

# time complexity: O(n),O(n)
# space complexity: O(1),O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))