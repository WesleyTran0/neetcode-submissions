class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        mult = 1

        for i in nums:
            res.append(mult)
            mult *= i
        
        mult = nums[len(nums) - 1]
        for i in range(len(nums) - 2, -1, -1):
            res[i] *= mult
            mult *= nums[i]
        return res