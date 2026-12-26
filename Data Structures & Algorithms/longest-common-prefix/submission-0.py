class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        base = min(strs, key=len)        
        length = len(base)               
        for word in strs:
            temp = 0
            for i in range(length):      
                if word[i] == base[i]:
                    temp += 1
                else:
                    break                
            length = min(length, temp)
        return base[:length]