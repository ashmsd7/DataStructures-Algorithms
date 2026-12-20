class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # #brute force -> all subarrays
        # n = len(nums)
        # res = 0
        # for i in range(n):
        #     cur_min , cur_max = float('inf') , -float('inf')
        #     for j in range(i,n):
        #         cur_min = min(cur_min,nums[j])
        #         cur_max = max(cur_max,nums[j])
        #         res+= cur_max - cur_min
            


        n = len(nums)
        res = 0
        stacker = []

        #contribution as minimum
        for i in range(n+1):
            while stacker and nums[stacker[-1]] > (nums[i] if i<n else -float('inf')):
                j = stacker.pop()
                k = stacker[-1] if stacker else - 1
                res-= nums[j] * (i-j) * (j-k) #k+1 to j and j to i 

            stacker.append(i)

        stacker = []
        #contribution as maximum
        for i in range(n+1):
            while stacker and nums[stacker[-1]] < (nums[i] if i<n else float('inf')):
                j = stacker.pop()
                k = stacker[-1] if stacker else -1
                res+= nums[j] * (i-j) *(j-k)

            stacker.append(i)

        return res



