class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = defaultdict(list)
        for word in strs:
            freq = [0] * 26
            for s in word:
                freq[ord(s) - ord('a')] += 1
            seen[tuple(freq)].append(word)
        return list(seen.values())