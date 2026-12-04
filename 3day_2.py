import re

testGrid = """
#...#
.....
.....
.....
#...#
"""

grid = testGrid.strip()

class Grid:
    grid:str
    gridStr:str
    dimension:int
    def __init__(self,grid:str):
        self.grid = grid.strip()
        self.gridStr = self.grid.replace('\n','')
        #assuming square grid
        self.dimension = len(grid.split())

    def __repr__(self) -> str:
        s = ""
        for r in self.grid.split():
            for i in range(self.dimension):
                s+=f" {r[i]}"
            s+="\n"
        return s

    def genSquareStr(self,sideLen:int)->str:
        # side ='#'+'.'*(sideLen-2)+'#'
        side =f'#[.#]{{{sideLen-2}}}#'
        # padding = ('.'*self.dimension)*(sideLen-2)+'.'*(self.dimension-sideLen)
        padding = f'[.#]{{{self.dimension*(sideLen-2)}}}[.#]{{{self.dimension-sideLen}}}'
        s=side+padding+side
        return s

    def countSquares(self)->int:
        count=0
        for i in range(2,self.dimension+1):
            rgx=self.genSquareStr(i)
            # count+=len([m for m in re.finditer(f"(?={rgx})",self.gridStr)])
            count+=len(re.findall(f"(?={rgx})",self.gridStr))
        return count
