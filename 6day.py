from typing import Set

exampleInput = """
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""

def genGraph(input:str)->dict[int,list[int]]:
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

def getEdges(graph:dict[int,list[int]])->list[set[int,int]]:
    edgeList=[]
    for node,edges in graph.items():
        for edge in edges:
            if {node,edge} not in edgeList:
                edgeList.append({node,edge})
    return edgeList

def edgeCount(graph:dict[int,list[int]])->dict[int,int]:
    countDict = {}
    edges = getEdges(graph)
    for node in graph.keys():
        countDict[node]=len([e for e in edges if node in e])
    return countDict

