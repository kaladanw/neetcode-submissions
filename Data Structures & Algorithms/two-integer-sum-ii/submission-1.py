class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # can short circuit if we ever see a number > target
        # 1-indexed so increment index by one in output
        # [1, 2, 3, 4], target = 6.5

        l, r = 0, len(numbers) - 1
        while l < r:
            currSum = numbers[l] + numbers[r]
            if currSum > target:
                r -= 1
            elif currSum < target:
                l += 1
            else: # currSum = target. end loop, return 1-indexed output
                return [l + 1, r + 1]
        # loop exits with no match, return empty list
        return []