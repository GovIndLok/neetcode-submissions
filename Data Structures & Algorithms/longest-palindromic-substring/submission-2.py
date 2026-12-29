class Solution:
    def longestPalindrome(self, s: str) -> str:
        ans = ""
        reslen = 0

        def loop(l, r):
            nonlocal ans, reslen
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > reslen:
                    ans = s[l:r+1]
                    reslen = r - l + 1
                l -= 1
                r += 1

           
        for i in range(len(s)):
            # odd
            l, r = i, i
            loop(l, r)
        
            # even 
            l, r = i, i + 1
            loop(l, r)

        return ans