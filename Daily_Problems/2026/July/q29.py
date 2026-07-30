from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def smallestPalindrome(self, s: str, k: int) -> str:
        n = len(s)
        m = n//2
        freq  = [0]*26
        for i in range(m):
            freq[ord(s[i])-97]+=1

        total = math.factorial(m)
        for i in range(26):
            total//=math.factorial(freq[i])

        if(k>total):
            return ""

        ans = []
        while m>0:
            for i in range(26):
                if(freq[i]==0):
                    continue

                cnt = total*freq[i]//m
                if(k>cnt):
                    k-=cnt
                else:
                    ans.append(chr(i+97))
                    freq[i]-=1
                    m-=1
                    total = cnt
                    break

        rev = ans[::-1]
        if(n%2==1):
            ans.append(s[n//2])

        ans.extend(rev)
        return "".join(ans)


# time complexity: O(26n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        s = si()
        k = ii()
        print(Solution().smallestPalindrome(s,k))