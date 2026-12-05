class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        self.nums = nums
        if len(set(self.nums)) == len(self.nums):
            return False
        return True
        




        