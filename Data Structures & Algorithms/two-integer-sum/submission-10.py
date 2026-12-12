class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, num in enumerate(nums):
            obj = target - num
            for j, num2 in enumerate(nums[i+1:]):
                if num2 == obj:
                    return [i, j + i + 1]