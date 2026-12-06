class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # the area increases as you go to the right (base grows)
        # height is constrained by the minimum of the two bars being compared -> min(i1, i2)
        # can have two pointers. want to put them at either end and then move whichever direction is more likely to increase my max area 
        # -> whichever bar is greater between heights[l] and heights[r] should stay and then i increment/decrement the other pointer
        # need an area integer for comparisons and to return
        # need left and right integer pointers
        maxArea = 0
        l, r = 0, len(heights) - 1
        while l < r:
            maxArea = max(maxArea, min(heights[l], heights[r]) * (r-l))
            if heights[l] < heights[r]:
                l += 1
            else:
                r -=1
        return maxArea