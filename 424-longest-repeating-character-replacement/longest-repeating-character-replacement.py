class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        memo=defaultdict(int)
        l=0
        maxstr=k
        
        for r in range(len(s)):
            ch=s[r]
            wsize=r-l+1
            memo[ch]+=1
            if wsize-max(memo.values())<=k:
                #Valid window
                maxstr=max(maxstr,wsize)
            else:
                while wsize-max(memo.values())>k:
                    memo[s[l]]-=1
                    l+=1
                    wsize-=1
        return maxstr

                 