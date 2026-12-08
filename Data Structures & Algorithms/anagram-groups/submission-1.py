class Solution:

    from collections import defaultdict
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res_map = defaultdict(list)

        for word in strs:
            char_mask = [0] * 26

            for c in word:
                char_mask[ord(c) - ord('a')] += 1
            
            res_map[tuple(char_mask)].append(word)
        return res_map.values()


       