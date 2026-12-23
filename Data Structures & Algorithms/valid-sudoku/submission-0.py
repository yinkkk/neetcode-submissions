class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]  # set(1),set(2)
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".":
                    continue

                #检测行中是否有这个元素
                if val in rows[i]:
                    return False
                else:
                    rows[i].add(val)
                
                #检测cols中是否有这个元素
                if val in cols[j]:
                    return False
                else:
                    cols[j].add(val)
                #检测boxes中是否有这个元素

                box_idx = (i // 3) * 3 + j // 3
                if val in boxes[box_idx]:
                    return False
                else:
                    boxes[box_idx].add(val)
        
        return True