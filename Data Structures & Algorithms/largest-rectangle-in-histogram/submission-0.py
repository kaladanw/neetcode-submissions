class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # compute area by using height and width
        # width is basically how far back can you extend the current rectangle you are examining
        # can only extend backwards if the current height is less than the heights you have encountered
        # maintain a stack with index and height
        # update the "start" of any rectangle whenever you encounter a height that is less than what's in the stack
        # update max area accordingly

        maxArea = 0
        stack = [] # index, height pairs

        for i, h in enumerate(heights):
            start = i
            while stack and h < stack[-1][1]:
                # what happens when  we can't extend
                index, height = stack.pop()
                maxArea = max(maxArea, height * (i - index))
                start = index
            stack.append((start,h))
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        return maxArea
