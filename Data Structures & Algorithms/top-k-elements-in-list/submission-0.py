class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]
        for n in nums:
            count[n] = 1 + count.get(n,0)
        for n, c  in count.items():
            freq[c].append(n)
        ## now that we have the frequencies, we need to return the top k frequenceis
        ## we should increment from the largest indicies as those are the greatest frequencies
        ## stop when we have k elements

        output = []
        for n in range(len(freq) - 1, 0, -1):
            for elem in freq[n]:
                output.append(elem)
                if len(output) == k:
                    return output
    
    
       