class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        n = len(arr)
        dp1 = [0]*n
        dp2 = [0]*n
        dp1[0] = arr[0] 
        dp2[-1] = arr[-1] 

        for i in range(1,n):
            dp1[i] = max(arr[i] , dp1[i-1]+arr[i])
        
        for i in range(n-2,-1,-1):
            dp2[i] = max(arr[i], dp2[i+1] + arr[i])
        
        maxx = max(dp1)

        for i in range(1,n-1):
            #if deletion ->
            delete = dp1[i-1] + dp2[i+1]
            #non delete ->
            non_delete = dp1[i-1] + arr[i] + dp2[i+1]
            maxx = max(maxx,delete,non_delete)

        return maxx