class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        wndw = set()
        best = 0
        l = 0
        for r in range(len(s)):
            while s[r] in wndw:
                wndw.remove(s[l])
                l += 1
            wndw.add(s[r])
            best = max(best, r - l + 1)
        return best