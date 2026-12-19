class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        l = len(board)

        r_set = [set() for _ in range(l)]
        c_set = [set()for _ in range(l)]
        grid_set = [[set() for _ in range(l//3)] for _ in range(l//3)] 



        for r in range(l):
            for c in range(l):
                n = board[r][c]

                if n == '.':
                    continue
                if n in r_set[r]:
                    return False
                if n in c_set[c]:
                    return False
                if n in grid_set[r//3][c//3]:
                    return False
                
                r_set[r].add(n)
                c_set[c].add(n)
                grid_set[r//3][c//3].add(n)
        return True