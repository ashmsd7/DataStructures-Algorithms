class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hasher = {}
        for i in range(len(nums)):
            hasher[nums[i]] = i
        
        for operation in operations:
            old , new = operation
            idx = hasher[old]
            nums[idx] = new
            del hasher[old]
            hasher[new] = idx
        
        return nums
        