class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        check = defaultdict(int)
        best = 0

        for i in nums:
            if not check[i]:
                check[i] = check[i - 1] + check[i + 1] + 1
                check[i - check[i - 1]] = check[i]
                check[i + check[i + 1]] = check[i]

                best = max(best, check[i])
        return best