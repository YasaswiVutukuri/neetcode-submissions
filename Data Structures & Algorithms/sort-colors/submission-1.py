class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        seen = {0:0,1:0,2:0}
        for i in range(len(nums)):
            if nums[i] in seen:
                seen[nums[i]]+=1
            index = 0
            for color in seen:
                count = 0
                while count < seen[color]:
                    nums[index] = color
                    index += 1
                    count += 1                
        

