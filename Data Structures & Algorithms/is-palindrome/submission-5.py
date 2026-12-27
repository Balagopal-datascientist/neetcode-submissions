class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=[char for char in s if char.isalnum()]
        s="".join(s).lower()
        print(s)
        print(s[::-1])
        return s==s[::-1]
        