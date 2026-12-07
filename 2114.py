class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        count=0
        for i in sentences:
            sen_count=i.count(" ")+1
            count=max(count,sen_count)
        return count