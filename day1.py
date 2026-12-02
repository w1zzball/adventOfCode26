f = open("./day1part1input.txt")
# print(f.read())
input=f.read()
testinput="""
57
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

for code in input.strip().splitlines():
    count[code]=count.get(code,0)+1;
l=list(count.items())
l.sort(reverse=True,key=lambda e:e[1])
total = 1
# print(l[:3])
for (code,count) in l[0:3]:
    total*=int(code)
# print(total)
# end of soln to part 1
total2=1
print(l[-3::])
for(code,_) in l[-3::]:
    print(code)
    total2*=int(code)
print(total2)
