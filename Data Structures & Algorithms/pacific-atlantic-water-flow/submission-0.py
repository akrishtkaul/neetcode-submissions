class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, columns = len(heights), len(heights[0])
        pac, atl = set(), set()
        output = []

        def atlantic(r , c, level):
            if r < 0 or c < 0 or r == rows or c == columns or heights[r][c] < level or (r, c) in atl:
                return
            
            atl.add((r, c))
            atlantic(r + 1, c, heights[r][c])
            atlantic(r - 1, c, heights[r][c])
            atlantic(r, c + 1, heights[r][c])
            atlantic(r, c - 1, heights[r][c])

        def pacific(r , c, level):
            if r < 0 or c < 0 or r == rows or c == columns or heights[r][c] < level or (r, c) in pac:
                return
            
            pac.add((r, c))
            pacific(r + 1, c, heights[r][c])
            pacific(r - 1, c, heights[r][c])
            pacific(r, c + 1, heights[r][c])
            pacific(r, c - 1, heights[r][c])

        for col in range(columns):
            pacific(0 , col, -1)
            atlantic(rows - 1 , col, -1)
         
        for row in range(rows):
            pacific(row , 0, -1)
            atlantic(row, columns - 1, -1)

        for r in range(rows):
            for c in range(columns):
                if (r, c) in pac and (r, c) in atl:
                    output.append([r, c])

        return output

            
    

        