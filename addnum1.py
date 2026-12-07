l1=[1,2,3]
l2=[2,3,4]
rev1=0
rev2=0
for i in reversed(l1):
    rev1=rev1*10+i
print(rev1)
for i in reversed(l2):
    rev2=rev2*10+i
print(rev2)
sum=rev1+rev2
result=[int(j) for j in str(sum)[::-1]]
print(result)