testGrid = """
#...#
.....
.....
.....
#...#
""".strip()

testGrid2="""
.#..#
.....
.....
.#..#
.....
""".strip()

class Grid:
    grid: str
    rows: list[str]
    cols: list[str]
    rowNum: int
    colNum: int
    def __init__(self,grid:str) -> None:
        self.grid = grid
        self.rows = grid.strip().split()
        self.rowNum = len(self.rows[0])
        self.colNum = len(self.rows)
        columns = [ "" for _ in range(self.colNum)]
        for i in range(self.colNum):
           for j in range(self.rowNum):
               columns[i]+=self.rows[j][i]
        self.cols = columns

    def __repr__(self) -> str:
        return self.grid

    def hasDown(self,x:int,y:int)->tuple[int,int]|bool:
        """checks if the column below x,y contains #"""
        if(y>=self.rowNum-1 or x>=self.colNum):
            #if at end
            return False
        col = self.cols[x]
        nextDown = col[y+1::].find("#")
        if nextDown==-1:
            #if no # found
            return False
        return(x,nextDown+y+1)

    def hasRight(self,x:int,y:int)->tuple[int,int]|bool:
        """checks if the column below x,y contains #"""
        if(x>=self.colNum-1 or y>=self.rowNum):
            #if at end
            return False
        row = self.rows[y]
        nextRight = row[x+1::].find("#")
        if nextRight==-1:
            #if no # found
            return False
        return(nextRight+x+1,y)
    

# def countSquares(grid:str):
#     rows, cols = getRowCol(grid)
#     rowNum = len(rows)
#     colNum = len(cols)
#     def hasDown(i,j):
#         if j==colNum:
#             return ((-1,-1),False)
#         else:
#             nextDwn = cols[i][j+1::].find("#")
#             if nextDwn == -1:
#                 return ((-1,-1),False)
#             else:
#                 return ((i,nextDwn+j+1),True)
#
#     def hasSquare(i,j):
#         out = True
#         hasDwn, nextDown = hasDown(i,j)
#         hasLft, nextLeft = hasLeft(i,j)
#     count = 0
#     for i in range(rowNum):
#         for j in range(colNum):
#             if rows[i][j]=="#"
            # if hasSquare(i,j)

