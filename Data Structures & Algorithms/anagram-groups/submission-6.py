class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #key is going to be 000..1..0 and value will be a list that I append strs[i]
        groups = defaultdict(list)
        for s in strs:
            key = [0] * 26 #00000...
            for c in s:
                index = ord(c) - ord('a') # ord(a) - ord(a) = 0
                key[index] += 1
            group_key = tuple(key)
            groups[group_key].append(s)

        return list(groups.values())
