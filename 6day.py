# from typing import Set
f = open("./6dayInput.txt")
input = f.read()
exampleInput = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

type graph = dict[int,list[int]]
type edges = list[set[int,int]]

def genGraph(input:str)->graph:
    graphDict = {}
    for line in input.strip().split("\n"):
        node, edges =line.split("-")
        edgeList = edges.split(",")
        node = int(node)
        edges = list(map(lambda e: int(e),edgeList))
        for edge in edges:
            e = graphDict.get(node,[])
            e.append(edge)
            graphDict[node]=e
    return graphDict

def getEdges(graph:graph)->edges:
    edgeList=[]
    for node,edges in graph.items():
        for edge in edges:
            if {node,edge} not in edgeList:
                edgeList.append({node,edge})
    return edgeList

def edgeCount(graph:graph)->dict[int,int]:
    countDict = {}
    edges = getEdges(graph)
    for node in graph.keys():
        countDict[node]=len([e for e in edges if node in e])
    return countDict

def stripOuter(graph:graph)->graph:
    stripped = []
    ec = edgeCount(graph)
    for node,count in ec.items():
        if count < 4:
            stripped.append(node)
    for node,edges in graph.items():
            graph[node]=[e for e in edges if e not in stripped]
    for node in stripped:
        graph.pop(node)
    return graph

g = genGraph(input)
while len(g)!=1:
    g=stripOuter(g)
print(g.keys())


