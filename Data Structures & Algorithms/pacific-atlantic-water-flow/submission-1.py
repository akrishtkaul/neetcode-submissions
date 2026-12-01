class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, columns = len(heights), len(heights[0])
        pac, atl = set(), set()
        output = []

        def dfs(r , c, visited, level):
            if r < 0 or c < 0 or r == rows or c == columns or heights[r][c] < level or (r, c) in visited:
                return
            
            visited.add((r, c))
            dfs(r + 1, c, visited, heights[r][c])
            dfs(r - 1, c, visited, heights[r][c])
            dfs(r, c + 1, visited, heights[r][c])
            dfs(r, c - 1, visited, heights[r][c])


        for col in range(columns):
            dfs(0 , col, pac, -1)
            dfs(rows - 1 , col, atl, -1)
         
        for row in range(rows):
            dfs(row , 0, pac, -1)
            dfs(row, columns - 1, atl, -1)

        for r in range(rows):
            for c in range(columns):
                if (r, c) in pac and (r, c) in atl:
                    output.append([r, c])

        return output

            
    

        