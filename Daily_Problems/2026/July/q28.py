from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def smallestPalindrome(self, s: str) -> str:
        half = len(s)//2 
        freq = [0]*26
        for i in range(half):
            freq[ord(s[i])-97]+=1

        ans = []
        for i in range(26):
            if(freq[i]==0):
                continue
            ans.extend([chr(i+97)]*freq[i])

        rev = list(reversed(ans))
        if(len(s)%2==1):
            ans.append(s[half])

        return "".join(ans+rev)

# time complexity: O(n)
# space complexity: O(1)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))