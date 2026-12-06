class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort array so that you can replicate twoSum 2

        nums.sort()
        res = []

        for i, val in enumerate(nums):
            if val > 0:  # no possible result because we are sorted and any sum would also be greater than 0
                break
            if i > 0 and val == nums[i-1]:
                continue
            l = i + 1
            r = len(nums) - 1

            while l < r:
                threeSum = val + nums[l] + nums[r]
                if threeSum < 0:
                    l += 1
                elif threeSum > 0:
                    r -= 1
                else:
                    res.append([val, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
        return res
