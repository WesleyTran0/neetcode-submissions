class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        seenS = [0] * 26
        for let in s:
            seenS[ord(let) - ord('a')] += 1
        
        for let in t:
            seenS[ord(let) - ord('a')] -= 1
        
        for count in seenS:
            if count != 0:
                return False
        return True

        