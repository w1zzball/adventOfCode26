from itertools import product
#[7] [*5] [1->9] [/3] [oct] [0->5] [9] [*9] [bksp]

class Microwave:
    number:str
    def __init__(self) -> None:
        self.number = "0"

    def __repr__(self) -> str:
        return self.number

    def reset(self)->None:
        self.number = "0"

    def append(self,n:str)->None:
        if self.number == "0":
            self.number = n
        else:
            self.number+=n

    def mult(self,n:str)->None:
        self.number=str(int(self.number)*int(n))

    def div(self,n:str)->None:
        self.number=str(int(self.number)//int(n))

    def repl(self,a:str,b:str)->None:
        self.number = self.number.replace(a,b)

    def toOct(self)->None:
        self.number=oct(int(self.number))[2:]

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
ex_buttons = [
        lambda m : m.append("9"),
        lambda m : m.mult("9"),
        lambda m : m.repl("1","9"),
        lambda m : m.div("2"),
        lambda m : m.toOct(),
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
