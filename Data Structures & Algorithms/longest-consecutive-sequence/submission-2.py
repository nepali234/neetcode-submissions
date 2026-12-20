class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        tracker = set(nums)
        curr_best = 1

        if not nums:
            return 0


        for n in tracker:
            if n - 1 in tracker:
                continue
            length = 1
            while n + length in tracker:
                length += 1
                curr_best = max(curr_best, length)
        return curr_best