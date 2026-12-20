class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        N = len(nums)

        result = 0
        for i in range(N):
            Max = Min = nums[i]
            for j in range(i, N):
                Max = max(Max, nums[j])
                Min = min(Min, nums[j])

                result += Max - Min

        return result