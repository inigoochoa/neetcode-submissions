class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for word in strs:
            w_sorted = "".join(sorted(word))
            if w_sorted not in hashmap:
                hashmap[w_sorted] = [word]
            else:
                hashmap[w_sorted].append(word)
        return list(hashmap.values())
