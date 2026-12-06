class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # loop through list and store freq of each num in a map
        # have a frequency list where each index represents a freq -> freq[3] are nums that appear 3 times
        # loop through freq in reverse order and append each num to output
        # return when len(output) = k

        hashmap = {}
        z = len(nums)
        freq = [[] for i in range(z + 1)]

        for num in nums:
            hashmap[num] = 1 + hashmap.get(num, 0)
        
        for n, c in hashmap.items():
            freq[c].append(n)
        output = []
        for i in range(z, 0, -1):
            for num in freq[i]:
                output.append(num)
                if len(output) == k:
                    return output

        