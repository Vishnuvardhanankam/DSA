def revnum(n):
    res=0
    while(n>0):
        r=n%10
        res=res*10+r
        n=n//10
    print(res)
revnum(23)