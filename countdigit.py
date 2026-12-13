def countdigit(n):
    cou=0
    while(n>0):
        cou+=1
        n=n//10
    print(cou)
countdigit(23356)