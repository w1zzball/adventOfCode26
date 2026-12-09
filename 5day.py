from itertools import product
#[7] [*5] [1->9] [/3] [oct] [0->5] [9] [*9] [bksp]

class Microwave:
    number:str
    def __init__(self) -> None:
        self.number = "0"

    def update(self,n:str)->None:
        if len(n)>4:
            pass
        else:
            self.number = n

    def __repr__(self) -> str:
        return self.number

    def reset(self)->None:
        self.number = "0"

    def append(self,n:str)->None:
        if self.number == "0":
            self.number = n
        else:
            self.update(self.number+n)

    def mult(self,n:str)->None:
        self.update(str(int(self.number)*int(n)))

    def div(self,n:str)->None:
        self.update(str(int(self.number)//int(n)))

    def repl(self,a:str,b:str)->None:
        self.number = self.number.replace(a,b)

    def toOct(self)->None:
        self.update(oct(int(self.number))[2:])

    def bksp(self)->None:
        if(len(self.number)==1):
            self.number="0"
        else:
            self.number=self.number[:-1]


buttons = [
        lambda m : m.append("7"),
        lambda m : m.mult("5"),
        lambda m : m.repl("1","9"),
        lambda m : m.div("3"),
        lambda m : m.toOct(),
        lambda m : m.repl("0","5"),
        lambda m : m.append("9"),
        lambda m : m.mult("9"),
        lambda m : m.bksp(),
        lambda m: m,
        lambda m: m,
        ]

m = Microwave()
combos = list(product(buttons,buttons,buttons))

reachableNums = []
# reachableStr = []
for combo in combos:
    for f in combo:
        f(m)
    # reachableStr.append(m.number)
    if int(m.number) not in reachableNums:
        reachableNums.append(int(m.number))
    m.reset()
print(sum(reachableNums))

morebtns = [
        lambda m: m.mult("5") ,
        lambda m: m.append("7"),
        lambda m: m.toOct(),
        lambda m: m.repl("0","5"),
        lambda m: m.append("9"),
        lambda m: m.mult("9"),
        ]
# combos = list(product(morebtns,morebtns,morebtns,morebtns,morebtns,morebtns))

def getOcts(n:int)->list[int]:
    if(n<8):
        return [n]
    octl = oct(n)[2:]
    arr = []
    while(len(octl)<5):
        if octl not in arr:
            arr.append(int(octl))
            # print(octl)
        octl = oct(int(octl))[2:]
    return arr

def getMults(n:int,m:int)->list[int]:
    if(n<=1):
        return [n]
    arr = []
    mult = n*m
    while mult < 10000:
        if mult not in arr:
            arr.append(mult)
        mult*=m
    return arr

def getAppends(n:int,m:int)->list[int]:
    arr = []
    if n==0:
        s = str(m)
    else:
        s = str(n)+str(m)
    while len(s)<5:
        arr.append(int(s))
        s+=str(m)
    return arr

def getRepl(l:list[int],a:str,b:str)->list[int]:
    arr = []
    for n in l:
        s=str(n).replace(a,b)
        arr.append(s)
    return arr

def moreButtons(l:list[int])->list[int]:
    arr = l 
    for n in reachableNums:
        print(n)
        arr+=getOcts(n)
        arr+=getAppends(n,7)
        arr+=getAppends(n,9)
    arr += getRepl(arr,"1","9")
    arr += getRepl(arr,"0","5")
    return arr

# moreNums = moreButtons( reachableNums )
# moreNums=list(set(moreNums))


