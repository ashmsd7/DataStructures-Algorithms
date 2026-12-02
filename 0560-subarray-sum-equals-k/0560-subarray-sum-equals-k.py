class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        hasher = {0:1}
        curr_sum = 0
        res = 0

        for num in nums:
            curr_sum+=num
            # if curr_sum == k:
            #     res+=1 -> we need not write this explicitly as 0 is already existing in our hashmap.
            
            difference = curr_sum - k
            if difference in hasher:
                res+= hasher[difference]
            
            hasher[curr_sum] = hasher.get(curr_sum,0) + 1
        
        return res

        