class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        
        #checks row duplicates
        for row in board:
            seen=set()
            for x in row:
                if x in seen and x!=".":
                    return False
                seen.add(x)
        #Checks col duplicates 
        for i in range(len(board)):
            seen_col=set()
            for j in range(len(board)):
                if board[j][i] in seen_col and board[j][i] != ".":
                    return False
                seen_col.add(board[j][i])
        #Checks 3x3 duplciates 
        b1=board[:3]  
        b2=board[3:6]
        b3=board[6:9]

        squares=collections.defaultdict(set)
        for r in range(9):
            for c in range(9):
                if board [r][c] ==".":
                    continue
                if board[r][c] in squares[(r//3, c//3)]:
                    return False
                
                squares[(r//3,c//3)].add(board[r][c])
        return True

        
                
        


        
   
    

        
