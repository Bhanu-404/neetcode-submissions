class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count = [0] * 3
        for num in nums:
            count[num] += 1
        
        p = 0
        for i in range(3):
            k = count[i]
            while k != 0:
                nums[p] = i
                p += 1
                k -= 1