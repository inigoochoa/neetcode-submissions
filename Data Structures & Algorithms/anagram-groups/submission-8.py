class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}
        for s in strs:
            s_key = "".join(sorted(s))
            if s_key in hashmap:
                hashmap[s_key].append(s)
            else:
                hashmap[s_key] = [s]
        return list(hashmap.values())