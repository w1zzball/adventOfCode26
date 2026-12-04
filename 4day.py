"""
rgbrgbrgbr->rgb
?rv->vrv
o??v??y->ovyvo
??bg?v??->bvbg
?b?????->b
?????->*
"""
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
    return code[0:idx+1]

