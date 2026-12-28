class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        freq_dict = defaultdict(int)
        n = len(nums)
        for num in nums:
            freq_dict[num]+=1
        for ele, count in freq_dict.items():
            if count > n/2:
                return ele


