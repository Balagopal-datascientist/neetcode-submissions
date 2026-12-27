class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=[char.lower() for char in s if char.isalnum()]
        s="".join(s).lower()
        
        return s==s[::-1]
        