class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # build an array of the products up to that point
        # loop through array in reverse.
        # build up running "postfix" product of the elements that come after the current element
        # (since we're in reverse this technically happens before actually seeing the current element)
        # multiply prefix array element for the current element by the postfix and store in output
        # after loop ends, current values will be stored in output
        # for Input: nums = [1,2,4,6]
        # intermediate_products = [1, 1, 2, 8]
        # flow is:
        #Input: nums = [1,2,4,6] -> intermediate_products = [1, 1, 2, 8] -> Output: [48,24,12,8]

        output = [1] * len(nums)
        prefix = 1

        for i in range(len(nums)):
            output[i] = prefix
            prefix *= nums[i]
        
        # second pass using output array as prefix and then multiplying that by a running postfix product
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= postfix
            postfix *= nums[i]
        return output