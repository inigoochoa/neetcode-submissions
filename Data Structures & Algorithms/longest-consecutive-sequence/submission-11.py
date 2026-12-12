class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        max_l = 0
        for n in numSet:
            if n-1 not in numSet:
                length = 0
                while n+length in numSet:
                    length += 1
                max_l = max(max_l, length)
        return max_l
                