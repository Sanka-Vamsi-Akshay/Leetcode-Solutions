class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        res = -1
        minn = float("inf")
        rTot = sum(nums)
        n = len(nums)
        lTot = 0
        for i in range(n - 1):
            lTot += nums[i]
            rTot -= nums[i]
            tmp = abs((lTot // (i + 1)) - (rTot // (n - i - 1)))
            if tmp < minn: 
                res = i
                minn = tmp
        if ((lTot + rTot) // n) < minn: return n - 1
        return res