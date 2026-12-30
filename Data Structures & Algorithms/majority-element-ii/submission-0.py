class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = []
        freq_dict = defaultdict(int)
        for num in nums:
            freq_dict[num]+=1
        for key, value in freq_dict.items():
            if value > n//3:
                ans.append(key)
        return ans
        