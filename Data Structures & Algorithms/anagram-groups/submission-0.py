class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs) == 1:
            return [strs]
        # create a count array for each string which checks the count of each letter in the string
        # put these counts into a hashmap and compare with other string count arrays
        # arrays with the same values for each letter will be grouped together in the map

        map = defaultdict(list)
        for s in strs:
            count = [0] * 26
            
            for c in s:
                count[ord(c) - ord('a')] += 1

            map[tuple(count)].append(s)

           
        return map.values()