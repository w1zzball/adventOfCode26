class Microwave:
    number:str
    buttons = [] 
    def __init__(self) -> None:
        self.number = "0"
        self.buttons=[self.append, self.mult,self.div,self.toOct,self.bksp ]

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

    def toOct(self,_:str)->None:
        self.number=oct(int(self.number))[2:]

    def bksp(self,_:str)->None:
        if(len(self.number)==1):
            self.number="0"
        else:
            self.number=self.number[:-1]

