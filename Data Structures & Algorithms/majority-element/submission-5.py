class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        num = nums[0]
        loss = 0
        for i in range(len(nums)):
            if loss == 0:
                num = nums[i]
            if num != nums[i]:
                loss -= 1
            else:
                loss += 1
        return num