class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        nums = nums1 + nums2
        sort_nums = sorted(nums)
        n = len(sort_nums)
        mid = n//2
        if len(sort_nums) % 2 != 0:
            return sort_nums[mid]
        else:
            median=(sort_nums[mid]+sort_nums[mid-1])/ 2
        return median