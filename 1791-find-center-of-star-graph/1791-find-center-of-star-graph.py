class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        val1 , val2 = edges[0]
        if val1 in edges[1]:
            return val1
        else:
            return val2
        
        