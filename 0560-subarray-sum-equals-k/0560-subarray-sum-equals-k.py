class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hasher = {0:1}
        res = 0
        curr_sum = 0

        for num in nums:
            curr_sum+=num
            needed = curr_sum - k
            if needed in hasher:
                res+=hasher[needed]
            
            hasher[curr_sum] = hasher.get(curr_sum,0) + 1
        
        return res

        