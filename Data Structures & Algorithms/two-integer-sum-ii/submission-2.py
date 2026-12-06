class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # sorted ascending order
        # return indices of two nums in numbers that add to target
        # [2, 3, 4, 5] target = 6
        # target - 2 = 3
        # have two pointers, one starting from numbers[0] and the other from numbers[-1]
        # compare their sum to target. if it's greater than target, then decrement the right pointer by one because we want to decrease the overall sum
        # if it's less than, then increment the left pointer by one because we want to increase the overall sum
        # looping through the whole array we will either find a match or exit the loop. this works because of the initial sorted order

        l, r = 0, (len(numbers) - 1)

        while l < r:
            comp = numbers[l] + numbers[r]
            if target == comp:
                return [l + 1, r + 1]
            elif comp > target:
                r -= 1
            else:
                l += 1
        