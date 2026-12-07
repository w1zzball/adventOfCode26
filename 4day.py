"""
rgbrgbrgbr->rgb
?rv->vrv
o??v???y->ovyvo
??bg?v??->bvbg
?b?????->b
?????->*
"""
from os import replace
import re


def genInstructions(code:str)->str:
    #case "???...?"
    if all(map(lambda e: e=='?',code)):
        return "r"
    #case single character
    stripped = code.replace("?","")
    if ( len(set(stripped)) == 1 ):
        return stripped[0];
    #cut off trailing ???
    matches = [m for m in re.finditer("(?=([a-n]\\?))",code)]
    idx,_= matches[-1].span()
    trimmed = code[0:idx+1]
    

def canMatch(regx:str,string:str):
    s = string*len(string)
    if(regx.startswith("r'")):
        return re.findall(regx,s)
    else:
        return regx in s 
    
def toRegex(s:str)->str:
    """????a"->...."""
    return s.replace("?",".")


def bruteForce(code:str):
    charList = ["r","o","y","g","b","v","?"]
    chars = [c for c in charList if c in code ]
    codeRegex = code.replace("?",".")
    if chars == ["?"]:
        return "r"
    else:
        shortest = ""
        for i in range(len(code)):
            if code[i]!="?":
                shortest+=f"{code[i]}"
            else:
                shortest+=chars[0]
            if(set(shortest)==(set(code)-set("?"))):#if they contain all the chars
                matches = re.findall(codeRegex,shortest*(len(code)//len(shortest)+1))
                if (matches!=[]):
                    return shortest
    return code.replace("?","r")

def checkPossible(code:str,div:int)->bool:
    for i in range(div):
        pos = i;
        baseChar = code[pos]
        while pos < len(code):
            testChar = code[pos]
            if baseChar == "?":
                baseChar = testChar
            elif testChar != "?" and testChar != baseChar:
                return False
            pos+=div
    return True

def getMin(code:str)->int:
    for i in range(1,len(code)):
        if checkPossible(code,i):
            return i
    return len(code)

def part1():
    f = open("./4dayInput.txt")
    input = f.read()
    codes = input.split()
    total=0;
    for code in codes:
        total+=getMin(code)
    return total

f = open("./4dayInput.txt")
inp = f.read()
code = inp.replace("\n","")

