class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        last_valid = n-1
        for i in range(n-2, -1, -1):
            if i + nums[i] >= last_valid:
                last_valid = i
        return last_valid == 0