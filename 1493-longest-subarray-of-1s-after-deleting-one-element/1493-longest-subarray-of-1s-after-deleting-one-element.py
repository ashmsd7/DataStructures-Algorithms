class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        #sliding window intuition -> keep track of window and ensure at max we only have one zero in the window.

        maxx = 0
        zeros = 0
        left = 0
        n = len(nums)

        for right in range(n):
            if nums[right] == 0:
                zeros+=1
            
            while zeros > 1:
                if nums[left] == 0:
                    zeros-=1
                left+=1
            
            maxx = max(maxx,right-left) #right-left and no + 1 , because we need to remove one element from our window so cancels out
        
        return maxx

        