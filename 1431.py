class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        c1=max(candies)
        l2=[]
        for i in candies:
            if(i+extraCandies>=c1):
                l2.append(True)
            else:
                l2.append(False)
        return l2