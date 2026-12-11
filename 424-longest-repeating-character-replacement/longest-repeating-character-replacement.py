class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        memo=dict()
        l=0
        maxstr=k
        def maxchar(memo):
            maxv=0
            for i in memo:
                if memo[i]>maxv:
                    maxv=memo[i]
                    maxc=i
            return maxc
        for r in range(len(s)):
            ch=s[r]
            wsize=r-l+1
            if ch in memo:
                memo[ch]+=1
            else:
                memo[ch]=1
            if wsize-memo[maxchar(memo)]<=k:
                #Valid window
                maxstr=max(maxstr,wsize)
            else:
                while wsize-memo[maxchar(memo)]>k:
                    memo[s[l]]-=1
                    l+=1
                    wsize-=1
        return maxstr

                 