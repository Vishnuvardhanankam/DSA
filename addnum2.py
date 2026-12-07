class Solution(object):
    def addTwoNumbers(self, l1, l2):
        num1=[]
        num2=[]
        while l1:
            num1.append(str(l1.val))
            l1=l1.next
        while l2:
            num1.append(str(l1.val))
            l1=l2.next
        sum=num1+num2
        return sum
sol=Solution()
print(sol.addTwoNumbers([1,2,3],[2,3,4]))
    