from collections import Counter
class Solution:
    def longestPalindrome(self, s: str) -> str:
        ctr = Counter(s)
        dupes = set([k if v>1 else None for k,v in ctr.items()])
        print(dupes)
        if len(dupes)==1 and None in dupes: return s[0]
        if not s or len(s)<=1:
            return s
        def isPalindrome(st:str):
            return st == st[::-1]
        
        palindrome = ""
        l,r = 0, len(s)-1
        while l<=r:
            #print(s[l:r+1])
            if s[l] in dupes:
                #print(s[l:r+1])
                #print(r)
                rr=r
                while l<=rr:
                    #print(rr)
                    if s[l]==s[rr] and isPalindrome(s[l:rr+1]) and len(s[l:rr+1]) > len(palindrome):
                        palindrome = s[l:rr+1]
                    rr-=1
                
 
            elif s[r] in dupes:
                ll = l
                while ll<=r:
                    if s[r]==s[ll] and isPalindrome(s[ll:r+1]) and len(s[ll:r+1]) > len(palindrome):
                        palindrome = s[ll:r+1]
                    ll+=1
                
            
            l+=1
            r-=1

        return palindrome