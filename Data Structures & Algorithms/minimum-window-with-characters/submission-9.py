class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        
        freqT = defaultdict(int)
        for i in t:
            freqT[i] += 1
        
        best, bestLen = "", float("inf")
        wndw = defaultdict(int)
        need = len(freqT)
        have = 0
        l = 0
        for r in range(len(s)):
            wndw[s[r]] += 1

            if s[r] in freqT and wndw[s[r]] == freqT[s[r]]:
                have += 1

            while have == need:
                if bestLen > (r - l):
                    best = s[l:r + 1]
                    bestLen = len(best)
                
                wndw[s[l]] -= 1
                if s[l] in freqT and wndw[s[l]] < freqT[s[l]]:
                    have -= 1
                l += 1
            

        return best
