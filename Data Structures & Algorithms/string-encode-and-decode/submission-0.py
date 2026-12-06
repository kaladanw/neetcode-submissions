class Solution:

    def encode(self, strs: List[str]) -> str:
        # need to put an identifier after each word and then join them together
        # can put the array index and a semi colon
        output_str = ""
        for word in strs:
            output_str += str(len(word)) + "#" + word
        return output_str
        # example 1 output: 4#neet4#code4#love3#you
    def decode(self, s: str) -> List[str]:
        output, i = [], 0

        while i < len(s):
            j = i
            # use j to detect a # delimeter
            # use i to capture the length of string and the first char of a string
            # we can be sure the "#" is our delimeter because we only increment to the next integer notifier
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            output.append(s[i:j])
            i = j
        return output

