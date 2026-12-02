class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = set()
        n = len(nums)
        nums.sort()
        for i in range(len(nums)):
            left = i+1
            right = n-1
            val = nums[i]
            while left<right:
                if nums[left]+nums[right]+val>0:
                    right-=1
                elif nums[left]+nums[right]+val<0:
                    left+=1
                else:
                    triplet = tuple([val,nums[left],nums[right]])
                    res.add(triplet)
                    left+=1
                    right-=1
            
        return list(res)
            
        