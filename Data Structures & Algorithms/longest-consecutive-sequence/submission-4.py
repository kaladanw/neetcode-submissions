class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        # gets rid of duplicates

        longest = 0

        for num in numSet:
            length = 1
            if num - 1 not in numSet:
                while (num + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest
        