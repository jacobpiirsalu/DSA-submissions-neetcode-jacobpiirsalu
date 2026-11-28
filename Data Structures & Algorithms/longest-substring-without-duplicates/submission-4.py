class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLen = 0
        unqchars = set()

        l,r=0,0
        currLen = 0
        while r<len(s):
            if s[r] not in unqchars:
                currLen+=1
                unqchars.add(s[r])
                maxLen = max(maxLen,currLen)
                r+=1
            else:
                while s[l]!=s[r]:
                    unqchars.remove(s[l])
                    l+=1
                    currLen-=1
                
                unqchars.remove(s[l])
                l+=1
                currLen-=1
        
        return maxLen