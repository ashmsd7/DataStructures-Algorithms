class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        rows = len(matrix)
        cols = len(matrix[0])

        left , right = 0 , rows - 1
        check_row = -1

        while left<=right:
            mid = (left + right) // 2
            if matrix[mid][0] <= target <= matrix[mid][cols-1]:
                check_row = mid
                break
            elif matrix[mid][0] > target:
                right = mid - 1
            else:
                left = mid + 1
        
        if check_row == -1 : 
            return False
        
        #retrieve row with element

        left , right = 0 , cols - 1
        while left <= right:
            mid = (left + right) // 2
            if matrix[check_row][mid] == target:
                return True
            elif matrix[check_row][mid] < target : 
                left = mid + 1
            else:
                right = mid - 1
        
        return False

        