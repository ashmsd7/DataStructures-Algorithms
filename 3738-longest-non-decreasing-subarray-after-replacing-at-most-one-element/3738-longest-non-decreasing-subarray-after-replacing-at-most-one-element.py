# class Solution:
#     def longestSubarray(self, nums: List[int]) -> int:
#         n = len(nums)
#         left = 0
#         maxx = 1
#         replace = False

#         for right in range(1,n):
#             if nums[right-1] > nums[right]:
#                 if not replace:
#                     if right+1 < n and nums[right-1] > nums[right+1]:
#                         maxx = max(right-left+1 , maxx)
#                         left = right
#                     else:
#                         replace = True
#                         continue
#                 else:
#                     left = right
#                     replace = False
#                     continue
            
#             maxx = max(right-left+1 , maxx)
        
        # return maxx
                
# class Solution:
#     def longestSubarray(self, nums: List[int]) -> int:
#         n = len(nums)
#         left = 0
#         maxx = 1
#         replace = False

#         for right in range(1, n):
#             if nums[right-1] > nums[right]:
#                 if not replace:
#                     replace = True
#                     continue
#                 else:
#                     left = right - 1
#                     replace = False

#                     if left > 0 and nums[left-1] > nums[left]:
#                         left = right

#             maxx = max(maxx, right-left+1)

#         return maxx

# class Solution:
#     def longestSubarray(self, nums: List[int]) -> int:
#         n = len(nums)
#         left = 0
#         maxx = 1
#         prev = -1

#         for right in range(1, n):
#             if nums[right - 1] > nums[right]:
#                 if prev != -1:
#                     left = prev + 1

#                 prev = right - 1

#             maxx = max(maxx, right - left + 1)

#         return maxx

#         n = len(nums)
#         inc = [1] * n
#         dec = [1] * n

#         for i in range(1, n):
#             if nums[i] >= nums[i-1]:
#                 inc[i] = inc[i-1] + 1

#         for i in range(n-2, -1, -1):
#             if nums[i] <= nums[i+1]:
#                 dec[i] = dec[i+1] + 1

#         ans = max(inc)

#         for i in range(n):
#             left = inc[i-1] if i > 0 else 0
#             right = dec[i+1] if i < n-1 else 0

#             ans = max(ans, left + 1 + right)

#         for i in range(1, n-1):
#             if nums[i-1] <= nums[i+1]:
#                 ans = max(ans, inc[i-1] + 1 + dec[i+1])

#         return min(ans, n)

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1]*n
        right = [1]*n

        for i in range(1,n):
            if nums[i-1] <= nums[i]:
                left[i] = left[i-1] + 1
        
        for i in range(n-2,-1,-1):
            if nums[i] <= nums[i+1]:
                right[i] = right[i+1] + 1
        
        maxx = max(left)

        for i in range(n):
            if i>0:
                maxx = max(maxx,left[i-1]+1)
            if i<n-1:
                maxx = max(maxx,right[i+1]+1)
            if 0<i<n-1:
                if nums[i-1] <= nums[i+1]:
                    maxx = max(maxx, left[i-1] + 1 + right[i+1])
        
        return maxx