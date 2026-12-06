class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # loop through nums and for each element, multiply the rest, then pass that into output
        # first scan for zeroes, if there is a zero then all non-zeroes are 0 in the output
        ## if the element is zero, then multiply the rest
        # if multiple zeroes encountered then everything is 0

        zeroCount = 0
        output = [0] * len(nums)
        for i in range(len(nums)):
            currProd = 1
            for j in range(len(nums)):
                if j == i:
                    continue
                currProd *= nums[j]
            output[i] = currProd

        return output
            


        