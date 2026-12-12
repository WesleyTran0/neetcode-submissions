class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        wndw = {}
        best = 0
        l = 0
        for r in range(len(s)):
            if s[r] in wndw:
                l = max(l, wndw[s[r]] + 1)
            wndw[s[r]] = r
            best = max(best, r - l + 1)
        return best