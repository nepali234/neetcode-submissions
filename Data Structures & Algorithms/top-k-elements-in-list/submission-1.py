class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        store = {}
        # n -> f

        for n in nums:
            store[n] = store.get(n , 0) + 1
        

        l1 = [[] for _ in range(len(nums) + 1)]
        for n, f in store.items():
            l1[f].append(n)
        
        res = []

        for i in range(len(l1) - 1, 0, -1):
            bucket = l1[i]
            for n in bucket:
                if len(res) ==k:
                    return res
                res.append(n)
        return res




        

    