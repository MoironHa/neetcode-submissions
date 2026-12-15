class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s) - 1
        l = 0
        r = n

        while l <= r:
            print(s[l])
            while l < n and not s[l].isalnum():
                l += 1
            while r > 0 and not s[r].isalnum():
                r -= 1
            if s[l].isalnum() and s[r].isalnum() and s[l].lower() != s[r].lower():
                return False
            else:
                l += 1
                r -= 1
        return True