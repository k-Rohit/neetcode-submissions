class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = list(s)
        temp = "".join(char.lower().strip() for char in l if char.isalnum())
        return temp == temp[::-1]
        
        