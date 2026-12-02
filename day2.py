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

print(totalDistance(input))
