class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # loop through array
        # check for existence of num - 1 for an element -> signifies if this is the start of a sequence
        # after this keep checking for existence of num + 1 until it doesn't exist in the array anymore
        # maintain a global length variable and update it whenever the current sequence becomes longer

        numSet = set(nums)
        longest = 0
        for num in nums:
            length = 1
            if num - 1 in numSet:
                length += 1
                num_plus_one = num + 1
                while num_plus_one in numSet:
                    length += 1
                    num_plus_one += 1
            longest = max(longest, length)
        return longest
        