class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        cnt_zero = 0
        n = len(nums)
        left = [0]*n
        right = [0]*n
        left[0] = 1 if nums[0] == 1 else 0
        right[-1] = 1 if nums[-1] == 1 else 0

        for i in range(1,n):
            if nums[i] == 1:
                left[i] = left[i-1] + 1
            else:
                cnt_zero+=1
        if cnt_zero == 0:
            return n - 1

        for i in range(n-2,-1,-1):
            if nums[i] == 1:
                right[i] = right[i+1] + 1


        maxx = max(left)
        for i in range(1,n-1):
            if nums[i] == 0:
                maxx = max(left[i-1] + right[i+1] , maxx)
        return maxx
