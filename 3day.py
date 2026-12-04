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

testGrid3="""
#.###
.##.#
##.##
.#.#.
.##.#
"""

class Grid:
    grid: str
    rows: list[str]
    cols: list[str]
    rowNum: int
    colNum: int
    def __init__(self,grid:str) -> None:
        self.grid = grid.strip()
        self.rows = grid.strip().split()
        self.rowNum = len(self.rows[0])
        self.colNum = len(self.rows)
        columns = [ "" for _ in range(self.colNum)]
        for i in range(self.colNum):
           for j in range(self.rowNum):
               columns[i]+=self.rows[j][i]
        self.cols = columns

    def __repr__(self) -> str:
        s = ""
        for r in self.rows:
            for i in range(self.colNum):
                s+=f" {r[i]}"
            s+="\n"
        return s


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

    def hasSquare(self,x:int,y:int)->bool:
        #from top left check if hasRight, then if, check if that has hasDown
        topRight = self.hasRight(x,y)
        if not topRight:
            return False
        assert type(topRight) == tuple
        _x,_y = topRight
        bottomRight = self.hasDown(_x,_y)
        if not bottomRight:
            return False
        #same but check down then right
        bottomLeft = self.hasDown(x,y)
        if not bottomLeft:
            return False
        assert type(bottomLeft)==tuple
        _x,_y = bottomLeft
        _bottomRight = self.hasRight(_x,_y)
        if not _bottomRight:
            return False
        if(_bottomRight == bottomRight):
            print(f"""
                  Square found 
                  TL:({x},{y}) 
                  TR:{topRight} 
                  BL:{bottomLeft} 
                  BR:{bottomRight}""")
            return True

    def countSquares(self)->int:
        count=0
        for x in range(self.colNum):
            for y in range(self.rowNum):
                if(self.rows[y][x]!="#"):
                    continue
                if(self.hasSquare(x,y)):
                    print(f"Square found starting at TR: ({x},{y})")
                    count+=1
        return count

