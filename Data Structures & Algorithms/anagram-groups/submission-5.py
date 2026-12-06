class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # construct letter frequency array for each word in strs
        # turn that array into a tuple so it can be used as a key for an anagramps map
        # add the computed key and corresponding word in strs as an entry to the anagrams map
        # return a list of the values in the map
        # time: looping through each letter in each word, so for n words where the longest word is m letters, the max time is O(n*m)
        # space: need a frequency array for each word. that list is bounded by length of the alphabet so it will always be 26 length, which is constant space. also need a map that can hold all the words from strs, so O(n), where n is number of words in strs

        anagrams = defaultdict(list)

        for word in strs:
            letter_frequency = [0] * 26
            for c in word:
                letter_frequency[ord(c) - ord('a')] += 1
            anagrams[tuple(letter_frequency)].append(word)
        return list(anagrams.values())
        