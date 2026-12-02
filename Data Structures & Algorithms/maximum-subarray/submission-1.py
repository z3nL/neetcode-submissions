class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = prev = nums[0]
        for i in range(1, len(nums)):
            prev = max(prev+nums[i], nums[i])
            res = max(res, prev)
        return res