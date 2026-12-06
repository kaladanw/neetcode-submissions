class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxA = 0
        l, r = 0, len(heights) - 1
        while l < r:
            height = min(heights[l], heights[r])
            maxA = max(maxA, height * (r-l))
            if height == heights[l]:
                l += 1
            elif height == heights[r]:
                r -= 1
            else:
                while l < r:
                    l += 1

        return maxA

        