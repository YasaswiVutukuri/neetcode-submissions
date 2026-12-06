class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums = sorted(nums)
        maj = len(nums)//2
        return nums[maj]