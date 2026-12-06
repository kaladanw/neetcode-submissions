class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # hashset method should still work here
        l, r = 0,1
    
        while r < len(numbers):
            cursum = numbers[l] + numbers[r]
            if cursum == target:
                break
            if cursum < target:
                r += 1
                l += 1
            if cursum > target:
                l -= 1
        return [l+1, r+1]


            
        