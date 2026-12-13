def sumdigit(n):
    res=0
    while(n>0):
        r=n%10
        res+=r
        n=n//10
    print(res)
sumdigit(23)