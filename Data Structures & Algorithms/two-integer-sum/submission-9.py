class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, num in enumerate(nums):
            obj = target - num
            if obj in hashmap:
                return [hashmap[obj], i]
            else:
                hashmap[num] = i
