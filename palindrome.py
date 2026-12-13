def palindrome(n):
    num=n
    res=0
    while(n>0):
        r=n%10
        res=res*10+r
        n=n//10
    if(num==res):
        print("palindrome")
    else:
        print("not")
palindrome(121)