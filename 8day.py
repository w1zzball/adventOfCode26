"""
Seed: nhvfdcbj
Password start: 1241
Password length: 16
"""
def genPassword(seed:str,pwStart:int,pwLen:int)->str:
    s = seed
    step=0;
    while(len(s)<pwStart+pwLen):
        s+=s[step:2*step+1][::-1]
        step+=1
    return s[pwStart-1:pwStart+pwLen-1]

print(genPassword("nhvfdcbj",1241,16))
