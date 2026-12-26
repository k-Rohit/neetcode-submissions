class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        new_list = sorted(strs, key=lambda x: len(x))
        base = new_list[0]
        length = len(base)                 # was 0
        for word in new_list[1:]:
            temp = 0
            for i in range(len(base)):
                if word[i] == base[i]:
                    temp += 1
                else:
                    break                  # stop at first mismatch
            length = min(length, temp)     # was max
        return base[:length]               # no need for the if/else now