class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        store = {}

        for n in nums:
            store[n] = store.get(n, 0) + 1
        
        list_store = [[] for _ in range(len(nums) + 1)]


        for n, f in store.items():
            list_store[f].append(n)

        ret_list = []
        for i in range(len(list_store) - 1, -1, -1):
            bucket = list_store[i]

            if bucket:
                for n in bucket:
                    ret_list.append(n)
                    if len(ret_list) == k:
                        return ret_list
                        


        #[] [1] [2, 3] [3]... []