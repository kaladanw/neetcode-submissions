class Solution:
    def isPalindrome(self, s: str) -> bool:
        # loop through s with a left and right pointer
        # check that s[left] and s[right] are alphanumeric, skip if not
        # if s[left] and s[right] are equal then continue loop
        # else exit loop early and return false
        # if loop gets through the entire word, then return true

        left, right = 0, len(s) - 1
        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -=1
        
        return True
