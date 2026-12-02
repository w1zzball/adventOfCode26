input:str = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
count = {}
print(input.splitlines())
for code in input.splitlines():
    count[code]=count.get(code,0)+1;
def sortfn(a,b):
    a1,a2 = a
    b1,b2 = b
    return a2>b2
l=list(count.items())
l.sort(reverse=True,key=lambda e:e[1])
print(l)
