def distance(start:str,wp:str)->int|ArithmeticError:
    table = "roygbv"
    if((start not in table) or (wp not in table)):
        return ArithmeticError("instruction not in table")
    tlen = len(table)
    startIdx = table.find(start)
    wpIdx = table.find(wp)
    if(wpIdx>startIdx):
        return wpIdx -startIdx 
    elif(startIdx>wpIdx):
        return tlen - startIdx + wpIdx
    else: 
        return 6
