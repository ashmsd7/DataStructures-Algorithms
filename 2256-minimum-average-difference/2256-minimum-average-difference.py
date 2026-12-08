class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)

        prefix = 0
        min_diff = float('inf')
        res_idx = 0

        for i in range(n):
            prefix += nums[i]

            left = prefix // (i + 1)

            if i == n - 1:
                right = 0
            else:
                right = (total - prefix) // (n - i - 1)

            diff = abs(left - right)

            if diff < min_diff:
                min_diff = diff
                res_idx = i

        return res_idx