class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        reg = {}
        for i, n in enumerate(nums):
            obj = target - n
            if obj in reg:
                return[reg[obj], i]
            else:
                reg[n] = i

