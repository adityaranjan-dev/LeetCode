class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        actual_sum = sum(nums)
        unique_sum = sum(set(nums))

        return [actual_sum - unique_sum, expected_sum - unique_sum]