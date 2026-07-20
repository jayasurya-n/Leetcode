from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def smallestSubsequence(self, s: str) -> str:
        stack = []
        seen = [False]*26

        last = [-1]*26
        for i,ch in enumerate(s):
            last[ord(ch)-97] = i
        
        for i,ch in enumerate(s):
            val = ord(ch)-97
            if(seen[val]):
                continue
            
            while stack and stack[-1]>val and last[stack[-1]]>i:
                top = stack.pop()
                seen[top] = False
            
            stack.append(val)
            seen[val] = True
        
        
        for i,val in enumerate(stack):
            stack[i] = chr(97+val)
        return "".join(stack)

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))