class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_len = 0
        nums = set(nums)
        for n in nums:
            curr_len = 0
            if n-1 in nums:
                continue
            while (n + curr_len) in nums:
                curr_len += 1
            max_len = max(max_len, curr_len)
        return max_len