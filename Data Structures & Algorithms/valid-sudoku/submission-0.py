class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = set()
        col = set()
        boxes = set()
        for i in range(9):
            for j in range(9):
                num = board[i][j]
                if num == ".":
                    continue
                rowkey = (i,num)
                colkey = (j,num)
                boxkey = (i//3, j//3, num)
                if rowkey in row or colkey in col or boxkey in boxes:
                    return False
                row.add(rowkey)
                col.add(colkey)
                boxes.add(boxkey)
        return True
