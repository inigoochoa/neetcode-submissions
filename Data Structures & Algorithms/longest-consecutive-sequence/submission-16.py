class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        max_len = 0
        for n in nums:
            if n-1 in nums:
                continue
            else:
                curr_len = 0
                while n+curr_len in nums:
                    curr_len += 1
            max_len = max(curr_len, max_len)
        return max_len
            