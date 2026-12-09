class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        best = 0
        wndw = defaultdict(int)

        maxf = 0
        l = 0
        for r in range(len(s)):
            wndw[s[r]] += 1
            maxf = max(maxf, wndw[s[r]])
            while (r - l + 1) - maxf > k:
                wndw[s[l]] -= 1
                l += 1
            
            best = max(best, r - l + 1)
        return best
        