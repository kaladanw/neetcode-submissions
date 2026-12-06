class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a mapping of target - int where the key is the difference value needed and the value is the index of each int in the array
        # input [3, 5 , 4, 6] -> 7-3 = 4 -> diff_map{4:0}

        diff_map = {}
        for i in range(len(nums)):
            if nums[i] in diff_map:
                return [diff_map[nums[i]], i]
            diff_map[target - nums[i]] = i
        
        