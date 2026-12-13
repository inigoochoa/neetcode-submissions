class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        reg = {}
        for n in nums:
            if n in reg:
                reg[n] += 1
            else:
                reg[n] = 1
        
        res = sorted(reg.keys(), key=reg.get, reverse=True)
        return res[:k]