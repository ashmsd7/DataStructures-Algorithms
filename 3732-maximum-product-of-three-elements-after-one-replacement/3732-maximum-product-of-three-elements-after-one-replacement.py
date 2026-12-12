class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        positive = [abs(num) for num in nums]
        positive.sort()
        return positive[-1] * positive[-2] * 10**5


        

        