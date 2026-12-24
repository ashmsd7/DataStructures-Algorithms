class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        left , right = 0 , n-1

        while left <= right:
            mid = (left + right) // 2 
            if nums[mid] == target:
                return mid
            elif nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[right] >= target > nums[mid]: 
                    left = mid + 1
                else:
                    right = mid - 1
            
        return -1

    # mid = 0, l = 0 , r = 1


        