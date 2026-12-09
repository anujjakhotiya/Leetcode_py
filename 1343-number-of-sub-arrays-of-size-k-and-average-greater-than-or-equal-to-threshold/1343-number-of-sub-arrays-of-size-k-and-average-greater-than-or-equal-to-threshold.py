class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        l,r=0,0
        sumi,cnt,max_cnt=0,0,float('-inf')
        while r<len(arr):
            sumi+=arr[r]
            if r-l+1>k:
                sumi-=arr[l]
                l+=1
            if r-l+1==k and (sumi/k)>=threshold:
                cnt+=1
            max_cnt=max(max_cnt,cnt)
            r+=1
        return max_cnt