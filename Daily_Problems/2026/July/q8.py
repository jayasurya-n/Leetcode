from typing import List,Optional
from collections import deque, defaultdict
import sys, math, heapq, bisect

si = lambda: input().strip()
ii = lambda: int(si())
lsi = lambda: list(input().strip().split())
lii = lambda: list(map(int,input().strip().split()))

pow10 = [1]*100001
mod = 10**9+7

for i in range(1,100001):
    pow10[i] = pow10[i-1]*10 % mod

class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        mod = 10**9+7

        psum = [0]*(n+1)
        pcount = [0]*(n+1)
        ptotal = [0]*(n+1)


        for i in range(1,n+1):
            dig = int(s[i-1])
            pcount[i] = pcount[i-1]
            ptotal[i] = ptotal[i-1]
            psum[i] = psum[i-1]

            if(dig!=0):
                psum[i] = psum[i-1] + dig
                psum[i]%=mod

                ptotal[i] = 10*ptotal[i-1]%mod + dig 
                ptotal[i]%=mod

                pcount[i] = pcount[i-1]+1

        ans = []
        for l,r in queries:
            l+=1
            r+=1
            
            power = pcount[r]-pcount[l-1]
            val = ptotal[r]- (ptotal[l-1]*pow10[power]%mod)
            val%=mod

            val*=(psum[r]-psum[l-1])%mod
            val%=mod   
            ans.append(val)
        
        return ans
    

        # n = len(s)
        # mod = 10**9+7

        # psum = [0]*(n+1)
        # pcount = [0]*(n+1)
        # ptotal = [0]*(n+1)

        # power = 1
        # for i in range(n-1,-1,-1):
        #     dig = int(s[i])
            
        #     psum[i] = psum[i+1] + dig
        #     psum[i]%=mod

        #     ptotal[i] = ptotal[i+1] + (dig*power)%mod
        #     ptotal[i]%=mod

        #     pcount[i] = pcount[i+1]+(1 if dig!=0 else 0)

        #     if(dig!=0):
        #         power*=10
        #         power%=mod
                
        # ans = []

        # for l,r in queries:
        #     val = (ptotal[l]-ptotal[r+1])%mod
        #     val = val*pow(pow10[pcount[r+1]],mod-2,mod)
        #     val%=mod

        #     dsum = (psum[l]-psum[r+1])%mod
        #     val*=dsum
        #     val%=mod

        #     ans.append(val)
        
        # return ans

# time complexity: O(n+q),O(n+q)
# space complexity: O(n),O(n)
if __name__ == "__main__":
    for _ in range(ii()):
        n = ii()
        arr = lii()
        print(Solution().func(arr,n))