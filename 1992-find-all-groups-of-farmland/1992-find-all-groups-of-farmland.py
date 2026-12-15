class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows = len(land)
        cols = len(land[0])

        # m*n matrix it is, we need to understand the property of a rectangle. we need to tell if particular cell belongs to a rectangle by checking its bottom , right and diagonal cells values.

        ans = []
        for i in range(rows):
            for j in range(cols):
                if land[i][j] == 0:
                    continue
                if (i>0 and land[i-1][j] == 1) or (j>0 and land[i][j-1] == 1):
                    continue
                
                right = i
                down = j
                while right < rows - 1  and land[right+1][j] == 1:
                    right+=1
                
                while down < cols - 1 and land[right][down+1] == 1:
                    down+=1
                
                ans.append([i,j,right,down])
            
        return ans


# class Solution:
#     def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
#         rows = len(land)
#         cols = len(land[0])

#         ans = []

#         for i in range(rows):
#             for j in range(cols):
#                 if land[i][j] == 0:
#                     continue

#                 if (i > 0 and land[i-1][j] == 1) or (j > 0 and land[i][j-1] == 1):
#                     continue

#                 right = i
#                 down = j

#                 while right < rows - 1 and land[right+1][j] == 1:
#                     right += 1

#                 while down < cols - 1 and land[right][down+1] == 1:
#                     down += 1

#                 ans.append([i, j, right, down])

#         return ans













        