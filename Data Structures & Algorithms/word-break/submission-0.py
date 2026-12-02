class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        len_s = len(s)
        dp = [False] * (len_s + 1) 
        dp[len_s] = True

        for i in range(len_s - 1, -1, -1):
            for word in wordDict:
                len_word = len(word)
                if (i + len_word) <= len(s) and s[i: i + len_word] == word:
                    dp[i] = dp[i + len_word]
                if dp[i]:
                    break
                
        
        return dp[0]