class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_dict = defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))
            word_dict[key].append(word)
        return [values for key, values in word_dict.items()]
        