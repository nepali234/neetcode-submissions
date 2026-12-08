class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use a map to count the number of occurances of a number

        count_map = {}

        # count num of occurances.
        for n in nums:
            count_map[n] = count_map.get(n, 0) + 1
        
        # in the worst case, we can have the same number n times.
        #so, max_freq = n

        freq_list = [[] for _ in range(len(nums) + 1)]

        # groups numbers with same freq in a list.

        for n, c in count_map.items():
            freq_list[c].append(n)
        # and now all we have to do is go from max freq to back until we get k elements.

        res = []
        for i in range(len(freq_list)-1, 0, -1):
            for n in freq_list[i]:
                res.append(n)
                if len(res) == k:
                    return res


        