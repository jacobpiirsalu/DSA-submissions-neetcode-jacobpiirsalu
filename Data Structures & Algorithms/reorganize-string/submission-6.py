from collections import Counter
import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        freqMap = Counter(s)
        maxHeap = [(-cntr, char) for char, cntr in freqMap.items()]
        heapq.heapify(maxHeap)
        ret = ""
        print(maxHeap)

        i=0
        for _ in s:
            #print(maxHeap)
            i+=1
            if maxHeap: negfreq,char = heapq.heappop(maxHeap)
            #print(char)
            if not ret or ret[-1]!=char:
                #normal case, just add to the output
                ret+=char
                if negfreq < -1: heapq.heappush(maxHeap,(negfreq+1,char))
            else: # ignore the top character if prev is the same
                if maxHeap:
                    nxtnegfreq,nxtchar = heapq.heappop(maxHeap)
                    #print(nxtchar)
                    ret+=nxtchar
                    if nxtnegfreq < -1: heapq.heappush(maxHeap,(nxtnegfreq+1,nxtchar))
                heapq.heappush(maxHeap,(negfreq,char))
        
        if maxHeap: 
            #print(maxHeap)
            return ""
        
        return ret



