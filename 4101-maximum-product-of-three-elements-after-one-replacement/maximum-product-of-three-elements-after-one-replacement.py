class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = [abs(x) for x in nums]
        nums.sort(reverse=True)

        return nums[0] * nums[1] * 100000
        