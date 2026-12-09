class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        s=list(s)
        r=0
        l=0
        st=0
        max_sum=0
        while r<len(s):
            if s[r] in "aeiou":
                st+=1
            if r-l+1==k:
                max_sum=max(max_sum,st)
                if s[l] in "aeiou":
                    st-=1
                l+=1
            r+=1
        return max_sum