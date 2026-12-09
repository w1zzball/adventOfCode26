from typing import Literal


exampleInput = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
type var = str
type op = str# Literal["at"] | Literal["from"] | Literal["between"]
type coords = tuple[int,int]
type operands = coords | tuple[coords,var] | tuple[var,var]
type token = tuple[var,op,operands] 

def tokenise(input:str)->list[token]:
    tokenList:list[token] = []
    for line in input.strip().split("\n"):
        l=line.split(" ")
        var=l[0]
        if " at " in line:
            op:op = l[2]
            coord = l[3].split(",")
            operands:operands = (int(coord[0]),int(coord[1]))
            tokenList.append((var,op,operands))
        elif " from " in line:
            op:op = l[3]
            coord = l[2].split(",")
            operands:operands = ((int(coord[0]),int(coord[1])),l[4])
            tokenList.append((var,op,operands))
        elif " between " in line:
            op:op = l[2]
            operands = (l[3],l[5])
            tokenList.append((var,op,operands))
    return tokenList

f= open("./7dayInput.txt")
input = f.read()
tokenDict = {}
for tok in tokenise(input):
    tokenDict[tok[0]]=tok

def solve(token):
    var, op, operands = token
    if op == "at":
        return operands
    elif op == "between": #between X and Y
        op1,op2 = operands
        t1 = tokenDict[op1]
        t2 = tokenDict[op2]
        newOp="at"
        newOperands = (( (solve(t1)[0]+solve(t2)[0]) )/2,( (solve(t1)[1]+solve(t2)[1]) )/2)
        return newOperands
    elif op == "from":
        coords,v = operands
        newOp="at"
        t = tokenDict[v]
        newOperands = (solve(t)[0]+coords[0],solve(t)[1]+coords[1])
        return newOperands



