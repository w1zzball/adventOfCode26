input = """
yyyrggroovgrgoryryvrvoogryyyvygrvrrgyrvyrgroggroggyvgryvvgyvogrgorgoroogggryrovryyooroyrvrvoyyoyvygvrryoyvorygggrryorogoyvogrrggyvoyovvrgogyyogrgrrrrogvrrrrrgyyoryrrygvggrrrroyrgrygororvggoygrvrgrryyryvyggrgrrrgrgorrvrggorryroogyyygyoyryvrgrgrrryrryryyogogovogoggrrryvrovroyyyrrvrrryyrrrvgggroogyyyrogvgyrogrggoygrovyvrygyrvoyroogvgorvvrorggvrvvvgrggggroyvogygvgoggvrogogyooyorrgyygyoooggrgryoygrgvrrrrryrryroogryovyovryrorooyrorygyvorgovyryvrgryrygryrrygoygorororrryvoovrryoryggrgrvyyrrrgvrrororgvgrgrroryoyygryrorrgooogyyoogoroygygyyyrgoyyogrrrvoyorrogogrggoygrrrvgoyvoyrggryrovvgoorgryorvgrgvroogorggrrovyrryyvrrryvrgggggorryyrggrgrorogrggogygvyrrrggoyryogoyygovrrvgyrvvrrrgryggyyrgrrrggrrgrvrvyrvyrrvrgygrrygrooyvyoovvyyrorrggogrgrorrvyrrroyoggyorrygoogorvgorrvgyvoggroyogrrovgrgoogrrovvogovvyryvyggyoygoyyvvvyvryvoyyyryyrrgrgryvoorrvyrvrggryogygrroygogyvrrrrooyoyrroryyoroorgvgogrrygyorovvoygoggrgoyygyyoorvryyvrgrggvorrgryoooyoygryyovrgoryyyvryrygyyroygoyovvrrgrygyygogrroo
""".strip()
def distance(start:str,wp:str)->int:
    table = "roygbv"
    # if((start not in table) or (wp not in table)):
    #     return ArithmeticError("instruction not in table")
    tlen = len(table)
    startIdx = table.find(start)
    wpIdx = table.find(wp)
    if(wpIdx>startIdx):
        return wpIdx -startIdx 
    elif(startIdx>wpIdx):
        return tlen - startIdx + wpIdx
    else: 
        return 6

def totalDistance(input:str)->int:
    total = 0
    start = "r"
    for c in input:
        total+=distance(start,c)
        start = c
    return total

def getCounts(input:str)->dict:
    counts = {}
    for c in list(input):
        counts[c]=counts.get(c,0)+1
    return counts

def buildInstruction(input:str)->str:
    start = "r"
    output=""
    counts = getCounts(input)
    while( counts !={}):
        #get tuple of counts.keys,distance 
        m = map(lambda e: distance(start,e),counts.keys())
        instrDist = list(zip(counts.keys(),m))
        instrDist.sort(reverse=True,key=lambda e: e[1])
        #find furthest instruction]
        inst = instrDist[0][0]
        #add first element to output
        output+=inst
        #set start = element added
        start=inst
        #subtract 1 from value of counts, pop if zero
        counts[inst]-=1
        if(counts[inst]==0):
            counts.pop(inst)
    return output

def simpleBuildInstruction(input:str)->str:
    l = list(input)
    l.sort(reverse=True,key=lambda e: distance('r',e))
    out = ""
    for c in l:
        out+=c
    return out

    


# print(buildInstruction(input))
print(totalDistance(simpleBuildInstruction(input)))
