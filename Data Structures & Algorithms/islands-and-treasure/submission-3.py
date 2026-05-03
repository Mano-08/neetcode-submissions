class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m = len(grid)
        n = len(grid[0])
        directions = [1,0,-1,0,1]
        q = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i,j))
        depth = 0
        visited = set()
        while q:
            nodes = len(q)
            for _ in range(nodes):
                (r,c) = q.popleft()
                if (r,c) in visited: continue
                visited.add((r,c))
                grid[r][c] = depth
                for d in range(4):
                    if r+directions[d]>=0 and r+directions[d]<m and c+directions[d+1]>=0 and c+directions[d+1]<n and grid[r+directions[d]][c+directions[d+1]] == 2147483647:
                        q.append((r+directions[d],c+directions[d+1]))
            depth+=1
    
                
