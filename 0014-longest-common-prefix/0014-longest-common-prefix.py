class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        target=strs[0]
        l=[]
        for i in target:
            l.append(i)
            ch="".join(l)
            flag=1
            for i in range(1,len(strs)):
                if not strs[i].startswith(ch):
                    flag=0
                    break
            if flag==0:
                l.pop()
                return "".join(l)
        return "".join(l)
