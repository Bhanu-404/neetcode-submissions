class Solution:
    def merge(self, right, left):
        i = j = 0
        merged = []
        while (i < len(right)) and (j < len(left)):
            if right[i] < left[j]:
                merged.append(right[i])
                i += 1
            else:
                merged.append(left[j])
                j += 1
        merged.extend(right[i:])
        merged.extend(left[j:])
        return merged

    def sortArray(self, nums: List[int]) -> List[int]:
        length = len(nums)
        if length <= 1:
            return nums
        mid = length // 2
        left = self.sortArray(nums[:mid])
        right = self.sortArray(nums[mid:])

        return self.merge(left, right)

