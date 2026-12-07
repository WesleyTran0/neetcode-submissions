class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)

        for i in nums:
            freq[i] += 1
        
        buckets = [[] for i in range((len(nums) + 1))]
        for key, val in freq.items():
            buckets[val].append(key)
        
        res = []
        for i in range(len(buckets) - 1, -1, -1):
            for val in buckets[i]:
                res.append(val)
                if len(res) == k:
                    return res
        