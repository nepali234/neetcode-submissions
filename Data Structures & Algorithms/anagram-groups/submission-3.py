class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        store = {}
        for word in strs:
            pattern_key = [0] * 26
            for c in word:
                idx = ord(c) - ord('a')
                pattern_key[idx] += 1
            if tuple(pattern_key) in store:
                stored_list = store[tuple(pattern_key)]
            else:
                stored_list = []
            stored_list.append(word)
            store[tuple(pattern_key)] = stored_list
        return list(store.values())
        
            