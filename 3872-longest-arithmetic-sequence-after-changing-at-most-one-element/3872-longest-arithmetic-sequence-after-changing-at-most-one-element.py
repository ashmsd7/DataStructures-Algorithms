class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:

        #arithmetic progression -> a , a+d , a+2d , a+3d .. we can focus on finding the outlier which doesnt satisfy the equation. But how to establish a starting point is something im thinking of

        #we need to track length of maximum sized window , because multiple arithmetic sequences can exist.

        # diff = nums[1] - nums[0]
        # max_len = 0
        # replace = False

        # for i in range(1,len(nums)-1):
        #     curr_diff = nums[i+1] - nums[i]
        #     if curr_diff == diff:
        #         curr_len+=1
        #         max_len = max(max_len,curr_len)
        #     else:
        #         if not replace:
        #             nums[i+1] = nums[i] + curr_diff



    #another day of trying pointer approach and failing, bidirectional dp it is.

    #maintain left and right differences, first calculate difference array then find out longest run with all equal differences(follows AP)
        # n = len(nums)
        # diff = [nan, *(b - a for a, b in pairwise(nums)), nan]
        # m = len(diff)
        # left , right = [1]* m , [1] *m
        # maxx = None

        # for i in range(1,m):
        #     if diff[i] == diff[i-1]:
        #         left[i] = left[i-1] + 1
        
        # for i in range(m-2,-1,-1):
        #     if diff[i] == diff[i+1]:
        #         right[i] = right[i+1] + 1 #reverse, so n-2
        
        # maxx = max(left) + 1

        # #replacement
        # for i in range(1,m-2):
        #     Sum = diff[i] + diff[i+1] #we calculate the sum of differences around the number we want to replace. If the sum is odd , it cannot be replaced. Say [3,5,6] is array and we need to replace 5 with something else that makes this an AP. condition would be 

        #     # x - 3 = 6 - x -> x = 4.5 // cant replace. therefore sum around it is expected to be even (and related to sequence we're continuing).
        #     if Sum%2!=0 :
        #         continue
            
        #     leftt = left[i-1] if 2*diff[i-1] == Sum else 0
        #     rightt = right[i+2] if 2*diff[i+2] == Sum else 0
            
        #     maxx = max(leftt + 2 + rightt , maxx) #replacing an element will introduce two new elements into our sequence.
        
        # return maxx

        # n = len(nums)

        # if n <= 2:
        #     return n

        # diff = [float('inf'), *(b - a for a, b in pairwise(nums)), float('inf')]
        # m = len(diff)

        # left, right = [1] * m, [1] * m

        # for i in range(1, m):
        #     if diff[i] == diff[i-1]:
        #         left[i] = left[i-1] + 1

        # for i in range(m-2, -1, -1):
        #     if diff[i] == diff[i+1]:
        #         right[i] = right[i+1] + 1

        # maxx = max(left) + 1

        # for i in range(1, m-2):
        #     Sum = diff[i] + diff[i+1]

        #     if Sum % 2 != 0:
        #         continue

        #     leftt = left[i-1] if 2 * diff[i-1] == Sum else 0
        #     rightt = right[i+2] if 2 * diff[i+2] == Sum else 0

        #     maxx = max(leftt + 2 + rightt, maxx)

        # return min(maxx, n)


        d = [nan, *(b - a for a, b in pairwise(nums)), nan]  
        m = len(d)
        left, right = [1] * m, [1] * m
        for j in range(1, m):
            if d[j] == d[j - 1]:
                left[j] = left[j - 1] + 1
        for j in range(m - 2, -1, -1):
            if d[j] == d[j + 1]:
                right[j] = right[j + 1] + 1
        ans = max(left) + 1  
        for j in range(1, m - 2):
            s = d[j] + d[j + 1]  
            l = left[j - 1] if 2 * d[j - 1] == s else 0
            r = right[j + 2] if 2 * d[j + 2] == s else 0
            ans = max(ans, l + 2 + r)
        return min(ans, len(nums) - 1) + 1


        





        