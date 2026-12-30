class Solution(object):
    def minSubArrayLen(self, target, nums):
        l = 0
        res = float('inf')
        currSum = 0
        for r in range(len(nums)):
            currSum += nums[r]
            while currSum >= target:
                w = r - l + 1
                res = min(res, w)
                currSum -= nums[l]
                l += 1
        return 0 if res == float('inf') else res