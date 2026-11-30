class Solution:
    def solve(self, board: List[List[str]]) -> None:


        rows = len(board)
        columns = len(board[0])
        seen_set = set()
        location = []

        def dfs(r, c, island_set):
            stack = [(r, c)]
            seen_set.add((r, c))
            while stack:
                cr, cc = stack.pop()
                island_set.add((cr, cc))
                for nr, nc in [(cr+1, cc), (cr-1, cc), (cr, cc+1), (cr, cc-1)]:
                    if (0 <= nr < rows and 0 <= nc < columns
                            and (nr, nc) not in seen_set
                            and board[nr][nc] == "O"):
                        seen_set.add((nr, nc))
                        stack.append((nr, nc))




        for r in range(rows):
            for c in range(columns):
                if board[r][c] == "O" and (r, c) not in seen_set :

                    o_set = set()

                    dfs(r, c, o_set)

                    location.append(o_set)

        for il in location:
            bordered = False
            for coordinate in il:
                row, column = coordinate
                if row == 0 or column == 0 or row == rows - 1 or column == columns - 1:
                    bordered = True
            
            if not bordered:
                for c in il:
                    r, col = c
                    board[r][col] = "X"

            


        







        