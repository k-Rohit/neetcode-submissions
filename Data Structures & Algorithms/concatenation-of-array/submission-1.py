class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * (2 * n)        # 6 empty seats
        for i in range(n):
            ans[i] = nums[i]       # first copy
            ans[i + n] = nums[i]   # second copy, one row later
        return ans