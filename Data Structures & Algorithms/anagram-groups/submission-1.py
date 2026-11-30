class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for char in strs:
            key = "".join(sorted(char))
            if key not in dict:
                dict[key] = []
            dict[key].append(char)
        return list(dict.values())