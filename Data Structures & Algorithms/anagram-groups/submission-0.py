class Solution:
    from collections import defaultdict
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        char_mask_map = defaultdict(list)

        for word in strs:
            char_mask = [0] * 26
            for c in word:
                idx = ord(c) - ord('a')
                char_mask[idx] += 1
            char_mask_map[tuple(char_mask)].append(word)
        return char_mask_map.values()


        