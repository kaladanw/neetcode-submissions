class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # need to find two integers, i j, that sum to target
        # can do target - current value in the array then check to see if that difference exists
        # in the array prior
        # can have a diff hash map, which maps previously seen values to their index to make
        # output easier to construct

        diffMap = {} # shape - key (the raw value), value (the index that value is at in nums)

        for i, n in enumerate(nums):
            diff = target - n
            # check if diff is in diffMap
            if diff in diffMap:
                return [diffMap[diff], i]
            else:
                diffMap[n] = i
    