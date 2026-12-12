class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        l, r = 0, len(height) - 1
        bestL = height[l]
        bestR = height[r]

        while l < r:
            if bestL < bestR:
                l += 1
                bestL = max(bestL, height[l])
                total += bestL - height[l]
            else:
                r -= 1
                bestR = max(bestR, height[r])
                total += bestR - height[r]
        return total
