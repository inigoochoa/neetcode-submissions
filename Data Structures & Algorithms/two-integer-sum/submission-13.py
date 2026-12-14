class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, n in enumerate(nums):
            obj = target - n
            if obj in hashmap:
                return [hashmap[obj], i]
            else:
                hashmap[n] = i