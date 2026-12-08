class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:

        # for [2,5,3,9,5,3] -> prefix would be [2,7,10,19,24,27]
        n = len(nums)

        prefix = [0]*(n)
        prefix[0] = nums[0]
        for i in range(1,len(nums)):
            prefix[i] = prefix[i-1] + nums[i]

        min_ans = float('inf')
        res_idx = None
        left , right = None , None
        for i in range(len(nums)):
            left = prefix[i] // (i+1)
            if i==n-1:
                right = 0
            else:
                right = (prefix[n-1] - prefix[i]) // (n-i-1)
            ans = abs(left-right)     
            if ans < min_ans:
                min_ans = ans
                res_idx = i
    
        return res_idx




        