class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPal(lo, hi):
            while lo < hi:
                if s[lo] != s[hi]:
                    return False
                lo += 1
                hi -= 1
            return True

        i, j = 0, len(s) - 1
        while i < j:
            if s[i] != s[j]:
                return isPal(i + 1, j) or isPal(i, j - 1)   # skip left OR skip right
            i += 1
            j -= 1
        return True