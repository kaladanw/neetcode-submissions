class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for each int in nums, want to see if you can add it with another int to get target
        diff_map = {}

        for i in range(len(nums)):
            diff = target - nums[i]
            # matching pair exists so need to return [index of diff (because it would have a lower index), i]
            if diff in diff_map:
                return [diff_map.get(diff), i]
            else:
                diff_map[nums[i]] = i
        
        