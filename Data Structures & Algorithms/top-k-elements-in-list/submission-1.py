class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map = {}

        # create a mapping of each input value and the number of times it appears in the list
        for num in nums:
            count_map[num] = 1 + count_map.get(num, 0)
        
        freq = [[] for i in range(len(nums) + 1)]

        # frequency array has number of appearances as the index and the values being the actual numbers that appear that many times
        for n, c in count_map.items():
            freq[c].append(n)
        
        # increment through array in reverse order because larger indicies means more frequency
        result = []
        for i in range(len(nums), 0, -1):
            for n in freq[i]:
                result.append(n)
                if len(result) == k:
                    return result
        
        