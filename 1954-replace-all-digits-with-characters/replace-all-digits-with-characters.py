class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = ""
        l = len(s)
        for i in range(0,l,2):
            ans += s[i] 
            if i<l-1:
                ans += chr(ord(s[i])+int(s[i+1]))

        return ans
        