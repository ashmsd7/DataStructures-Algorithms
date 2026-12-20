class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        #brute force -> all subarrays
        n = len(nums)
        res = 0
        for i in range(n):
            cur_min , cur_max = float('inf') , -float('inf')
            for j in range(i,n):
                cur_min = min(cur_min,nums[j])
                cur_max = max(cur_max,nums[j])
                res+= cur_max - cur_min
            
        return res
        