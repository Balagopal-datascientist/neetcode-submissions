class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Here is a correct implementation to be tested:
        anagram_map = {}
        for i in strs:
            key="".join(sorted(i))
            if key in anagram_map.keys():
                anagram_map[key].append(i)
            else:
                anagram_map[key]=[i]

        return list(anagram_map.values())


        