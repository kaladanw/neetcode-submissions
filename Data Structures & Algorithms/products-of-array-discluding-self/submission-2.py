class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix, postfix problem
        # save memory by using the output array to also store the postfix at that point(and then change it after computing)
        # loop through array and store the product up until that index at the SAME index in a prefix array
        # loop through array in reverse order and store product after that point in a postfix/output array
        # multiplying the prefix at that index by the current postfix would give the product except self for that position
        prefix = [1] * len(nums)
        prod = 1

        for i in range(len(nums)):
            prefix[i] = prod
            prod *= nums[i]
        
        # now prefix array is properly initialized ex. [1,2,4,6] -> [1, 1, 2, 8]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            prefix[i] *= postfix
            postfix *= nums[i]
        return prefix




        