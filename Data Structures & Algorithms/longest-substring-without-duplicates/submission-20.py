class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        best = 0
        wndw = {}
        l = 0

        for r in range(len(s)):
            if s[r] in wndw:
                l = max(wndw[s[r]] + 1, l)

            wndw[s[r]] = r 
            best = max(best, r + 1 - l)
        
        return best