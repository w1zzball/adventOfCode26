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

#Naive method
grid = testGrid2
rows = grid.split()
rowNum = len(rows[0])
colNum = len(rows)
columns = [ "" for i in range(colNum)]
for i in range(colNum):
    for j in range(rowNum):
        columns[i]+=rows[j][i]
