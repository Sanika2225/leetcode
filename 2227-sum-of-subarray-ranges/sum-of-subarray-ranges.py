class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        total = 0

        for i in range(len(nums)):
            minimum = maximum = nums[i]

            for j in range(i + 1, len(nums)):
                minimum = min(minimum, nums[j])
                maximum = max(maximum, nums[j])

                total += maximum - minimum

        return total