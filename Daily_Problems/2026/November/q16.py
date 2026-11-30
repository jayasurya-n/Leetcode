from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

class Solution:
    def digitSum(self, s: str, k: int) -> str:
        while len(s)>k:
            news = []
            for i in range(0,len(s),k):
                tsum = 0
                for j in range(i,min(i+k,len(s))):
                    tsum+=int(s[j])
                news.append(str(tsum))
            s = "".join(news)
            print(s)
        return s

# time complexity: O(n)
# space complexity: O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        s = si()
        k  = ii()
        print(Solution().digitSum(s,k))