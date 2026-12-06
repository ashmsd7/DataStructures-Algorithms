class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m , n = len(grid) , len(grid[0])
        tr , tc = target

        directions = [
            (-1,0,1),
            (0,1,2),
            (0,-1,8),
            (1,0,4)
        ]
        
        visited = set()
        q = deque()

        for r in range(m):
            for c in range(n):
                if (r==0 and grid[r][c] & 1) or (c==0 and grid[r][c] & 8) or (r == m-1 and grid[r][c] & 4) or (c==n-1 and grid[r][c] & 2):
                    visited.add((r,c))
                    q.append((r,c,1))

        while q:
            r , c , steps = q.popleft()

            if r == tr and c == tc:
                return steps

            for dr , dc,bit in directions:
                nr = r + dr  
                nc = c + dc

                if not (0<=nr<m and 0<=nc<n): #bounds
                    continue
                
                if not (grid[r][c] & bit): # connection with gates
                    continue
                
                if (nr,nc) not in visited:
                    visited.add((nr,nc))
                    q.append((nr,nc,steps+1))
        
        return -1





