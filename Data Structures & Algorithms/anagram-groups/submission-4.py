class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # make an array of letter frequency for each word in strs
        # turn the frequency array into a tuple which can be a key for that specific composition of words in an anagrams map
        # compare to anagrams map, if it already exists then append the word as a value for that hash key
        # if it's new then append it with the new word as the first value for that new key
        # return anagramps map

        anagrams = defaultdict(list)
        for i in range(len(strs)):
            letter_frequency = [0] * 26
            for c in strs[i]:
                letter_frequency[ord(c) - ord('a')] += 1
            anagrams[tuple(letter_frequency)].append(strs[i])
        return list(anagrams.values())