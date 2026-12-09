def genPassword(seed:str,pwStart:int,pwLen:int)->str:
    s = seed
    step=0;
    while(len(s)<pwStart+pwLen):
        s+=s[step:2*step+1][::-1]
        step+=1
    return s[pwStart-1:pwStart+pwLen-1]

def genSeq(seed:str,pwLen:int):
    s = seed
    step=0;
    while(len(s)<pwLen):
        s+=s[step:2*step+1][::-1]
        s=s[step+1:0]
        step+=1
    return s


PW_START_SALT=100000000000000
Seed= "nhvfdcbj"
Password_start= 1241
Password_length= 16
args = (Seed,Password_start,Password_length)
print(genPassword(*args))
