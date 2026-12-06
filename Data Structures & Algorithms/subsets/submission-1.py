class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        # 2^n possible subsets where n is the length of the list
        # each entry has the possibility of being length n -> so time complexity is O(n * 2^n)
        # dfs approach: if we haven't seen the current value in the subset we are currently making, then include it, else pop and go one layer deeper in the DFS tree
        #      1
        #   /     \
        # [1,2]   [1]

        res = []

        subset = []

        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            subset.append(nums[i])
            dfs(i+1)
            subset.pop()
            dfs(i+1)

        dfs(0)
        return res