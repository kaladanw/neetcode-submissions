class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            encoded += str(len(word)) + "*" + word
        return encoded

    def decode(self, s: str) -> List[str]:
        ## increment through the string with two pointers - one that stops when it reaches a #,
        ## another that captures the length of the word then goes right after the hash
        
        # sample input: "4*word3*too2***"
        decoded, i =[], 0
        j = i

        while i < len(s):
            while s[j] != "*":
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            decoded.append(s[i:j])
            i = j
        return decoded


