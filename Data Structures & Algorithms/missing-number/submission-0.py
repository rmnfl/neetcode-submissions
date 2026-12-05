class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        result = 0

        for num in nums:
            result = result ^ num

        for num in range(len(nums) + 1):
            result = result ^ num

        return result
        