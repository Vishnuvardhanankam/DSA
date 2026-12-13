def armstrong(n):
    num=n
    res=0
    while(n>0):
        r=n%10
        res+=r*r*r
        n=n//10
    if num==res:
        print("armstrong")
    else:
        print("not")
armstrong(371)