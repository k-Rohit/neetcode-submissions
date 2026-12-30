class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        ls = []
        j = 0
        for i in range(min(len(word1),len(word2))):
            ls.append(word1[i])
            ls.append(word2[i])
            j+=1
        if len(word1) > len(word2):
            while j < len(word1):
                ls.append(word1[j])
                j+=1
        else:
            while j < len(word2):
                ls.append(word2[j])
                j+=1
        return "".join(ls)
        
