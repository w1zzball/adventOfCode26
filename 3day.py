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


    def hasSquare(self,x:int,y:int,sideLen:int)->bool:
        try:
            TL=self.rows[y][x]=="#"
            TR=self.rows[y][x+sideLen+1]=="#"
            BL=self.rows[y+sideLen+1][x]=="#"
            BR=self.rows[y+sideLen+1][x+sideLen+1]=="#"
            return (TL and TR and BL and BR)
        except Exception :
            return False

    def countSquares(self)->int:
        count=0
        maxLen = self.colNum if self.colNum > self.rowNum else self.rowNum
        for i in range(maxLen,-1,-1):
            for x in range(self.colNum):
                for y in range(self.rowNum):
                    if(self.rows[y][x]!="#"):
                        continue
                    if(self.hasSquare(x,y,i)):
                        # print(f"Square found sideLen: {i+2} starting at TR: ({x},{y})")
                        count+=1
        return count

f=open("./mapDay3.txt")
input=f.read()
grid = Grid(input)
count = grid.countSquares()
print(count)
