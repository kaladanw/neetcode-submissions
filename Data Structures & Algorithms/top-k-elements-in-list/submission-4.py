class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # loop through list once and store frequency of each element in a dictionary
        # then make a frequency array where the index is the frequency and the values are a list of the elements with that frequency
        # loop through freq array in reverse order(larger indices are larger frequencies) and return elements until len(output) = k
        map = {}
        for num in nums:
            map[num] = 1 + map.get(num, 0)
        
        freq = [[] for i in range(len(nums) + 1)]

        for key, val in map.items():
            freq[val].append(key)
        
        output = []
        for i in range(len(nums), 0, -1):
            for n in freq[i]:
                output.append(n)
                if len(output) == k:
                    return output
        
