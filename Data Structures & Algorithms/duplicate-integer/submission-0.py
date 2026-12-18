class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nonDuplicateSet = set(nums)
        if len(nonDuplicateSet) < len(nums):
            return True
        else:
            return False
        