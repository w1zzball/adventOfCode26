exampleInput1="""
...#..
......
F...F.
L..7..
......
...#..
"""

class Board:
    grid:str 
    rows:list[str]
    cols:list[str]
    width:int
    height:int
    def __init__(self,s:str) -> None:
        self.grid = s.strip()
        self.rows = self.grid.split("\n")
        self.width = len(self.rows[0])
        self.height = len(self.rows)
        cols = []
        for i in range(self.width):
            column=""
            for j in range(self.height):
                column+= self.rows[j][i]
            cols.append(column)
        self.cols = cols 

    def __repr__(self) -> str:
        return self.grid

board = Board(exampleInput1)
