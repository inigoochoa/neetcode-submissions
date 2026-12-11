class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, num1 in enumerate(nums):
            obj = target - num1
            for j, num2 in enumerate(nums[i + 1: ]):
                if num2 == obj:
                    return [i, j + i + 1]
                
