class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # want to add tuple of temp, index to stack
        # loop through temperatures array and compare the current temp to the top of stack
        # if the current temp is greater than
        result = [0] * len(temperatures)
        stack = [] # temp, index

        for i, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                stackTemp, stackInd = stack.pop()
                result[stackInd] = i - stackInd
            stack.append((t, i))
        return result


        