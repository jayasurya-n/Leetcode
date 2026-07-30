from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        ans = active = sum([1 if ch=='1' else 0 for ch in s])
        s+='1'
        n = len(s)
        prevCnt = None
        currCnt = 0
        i = 0
        while i<n:
            if(i>0 and s[i]=='1' and s[i-1]=='0'):
                prevCnt = currCnt
                currCnt = 0
                i+=1
                continue
            elif(s[i]=='1'):
                i+=1
                continue

            while i<n and s[i]=='0':
                currCnt+=1
                i+=1
            
            if(prevCnt!=None):
                ans = max(ans,active+prevCnt+currCnt)
            
        return ans

        # ans = active = sum([1 if ch=='1' else 0 for ch in s])
        # s+='1'
        # prev = '1'
        # prevCnt = None
        # currCnt = 0

        # for ch in s:
        #     if(ch=='1' and prev=='0'):
        #         if(prevCnt!=None):
        #             ans = max(ans,active+prevCnt+currCnt)
        #         prevCnt = currCnt
        #         currCnt = 0

        #     elif(ch=='0'):
        #         currCnt+=1
            
        #     prev = ch
        
        # return ans
    
# time complexity: O(n),O(n)
# space complexity: O(1),O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))