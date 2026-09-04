from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        i = ans = 0
        freq = [0]*26

        for j in range(len(s)):
            ch = s[j]
            while i<=j and freq[ord(ch)-97]>=2:
                freq[ord(s[i])-97]-=1
                i+=1

            freq[ord(ch)-97]+=1
            ans = max(ans,j-i+1)

        return ans
    
# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))