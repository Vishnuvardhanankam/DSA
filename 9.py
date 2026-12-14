class Solution(object):
    def isPalindrome(self, x):
        num=x
        if x < 0:
            x *= -1
        res=0
        while(x>0):
            r=x%10
            res=res*10+r
            x=x//10
        if num==res:
            return True
        else:
            return False