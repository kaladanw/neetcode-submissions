class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1] * len(nums)
        prefix = 1

        # store product up until num for each num in the output list

        for i in range(len(nums)):
            output[i] = prefix
            # input: 1,2,4,6 -> output[1,1,2,8]
            prefix *= nums[i]
        
        # loop through nums in reverse and compute product after that point
        # store in output and that will be the final result because output initially has product before that point

        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            # nums[1,2,4,6] -> output[1,1,2,8] -> [48,24,12,8]
            output[i] *= postfix
            postfix *= nums[i]
        return output