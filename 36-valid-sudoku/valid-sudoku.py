class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        row=collections.defaultdict(set)
        coln=collections.defaultdict(set)
        sub=collections.defaultdict(set)
        for r in range(9):
            for c in range(9):
                val=board[r][c]
                if val==".":
                    continue
                if (val in row[r] or val in coln[c] or val in sub[(r//3,c//3)]):
                    return False
                row[r].add(val)
                coln[c].add(val)
                sub[(r//3,c//3)].add(val)
        return True