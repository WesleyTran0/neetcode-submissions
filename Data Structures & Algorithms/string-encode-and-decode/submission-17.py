class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            curLen = ""
            while s[i] != "#":
                curLen += s[i]
                i += 1
            res.append(s[i + 1:i + int(curLen) + 1])
            i = i + int(curLen) + 1
        return res

