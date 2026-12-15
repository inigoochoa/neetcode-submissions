class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        
        lista = sorted(hashmap.keys(), key=hashmap.get, reverse = True)
        return lista[:k]
