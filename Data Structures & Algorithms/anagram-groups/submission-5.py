class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # count -> [anagrams]

        store = {}

        for word in strs:
            # get its letter count
            count = [0] * 26
            for c in word:
                idx = ord(c) - ord('a')
                count[idx] += 1
            # count of this word is ready
            key = tuple(count)
            if key not in store:
                store[key] = []
            # key at least has an empty list
            store[key].append(word)
        return list(store.values())