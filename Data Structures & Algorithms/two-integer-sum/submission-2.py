class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        store = {}

        for i, n in enumerate(nums):
            n1 = target - n

            if n1 in store:
                return [store[n1], i]
            else:
                store[n] = i
        return []