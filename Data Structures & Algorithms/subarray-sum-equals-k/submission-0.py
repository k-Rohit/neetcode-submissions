class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0:1}
        count = 0
        running = 0
        for num in nums:
            running += num
            count = count + seen.get(running-k,0)
            seen[running] = seen.get(running,0)+1
        return count
        