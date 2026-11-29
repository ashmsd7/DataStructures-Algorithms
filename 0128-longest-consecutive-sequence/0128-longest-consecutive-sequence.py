class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        Hash = set()
        for num in nums:
            Hash.add(num)
        
        ans = 0
        for val in Hash:
            curr = 1
            if val - 1 not in Hash:
                while val + 1 in Hash:
                    curr+=1
                    val+=1

            ans = max(ans,curr)
        
        return ans