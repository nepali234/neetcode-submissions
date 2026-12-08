class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        container = set()

        for n in nums:
            if n in container:
                return True
            else:
                container.add(n)
        return False