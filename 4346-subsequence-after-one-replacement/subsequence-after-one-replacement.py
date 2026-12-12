class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        dp0 = 0
        dp1 = 0
        l = len(s)
        
        for i in range(len(t)):
            if s[dp1] == t[i]:
                dp1 += 1
            else:
                dp1 = max(dp0+1,dp1)
            if s[dp0] == t[i]:
                dp0 += 1
            if dp1 == l:
                break
        
        return dp1==l