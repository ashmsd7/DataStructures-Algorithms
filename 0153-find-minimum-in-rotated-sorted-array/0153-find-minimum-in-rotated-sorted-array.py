class Solution:
    def findMin(self, nums: list[int]) -> int:
        #logn -> binary search to find the minimum of an array basically. rotating doesnt come into the picture im assuming/

        n = len(nums)
        left , right = 0 , n-1

        while left < right:
            mid = left + (right-left)//2
            if nums[mid] <=nums[right]:
                 #all elements from mid to right are > than mid element so dont consider them
                right = mid
            else:
                left = mid + 1
            
        return nums[left]
        




        