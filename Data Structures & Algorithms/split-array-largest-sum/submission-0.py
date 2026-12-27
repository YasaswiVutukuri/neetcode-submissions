
class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:

        l = max(nums)
        r = sum(nums)

        while l < r:
            mid = (l + r) // 2

            current_sum = 0
            subarrays = 1

            for num in nums:
                if current_sum + num <= mid:
                    current_sum += num
                else:
                    subarrays += 1
                    current_sum = num

            if subarrays > k:
                l = mid + 1
            else:
                r = mid

        return l
