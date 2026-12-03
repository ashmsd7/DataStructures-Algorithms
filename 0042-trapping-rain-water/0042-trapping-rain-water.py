class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        max_left = height[0]
        max_right = height[n-1]
        l = 0
        r = n-1
        res = 0
        while l<r:
            if max_left < max_right:
                l+=1
                curr = height[l]
                max_left = max(curr,max_left)
                res+=max_left - curr
            else:
                r-=1
                curr = height[r]
                max_right = max(curr,max_right)
                res+= max_right - curr
        
        return res






        