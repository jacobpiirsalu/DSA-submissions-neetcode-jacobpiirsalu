from collections import Counter
import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        freqMap = Counter(s)
        maxHeap = [(-cntr, char) for char, cntr in freqMap.items()]
        heapq.heapify(maxHeap)
        ret = ""
        print(maxHeap)

        for _ in s:
            if maxHeap: negfreq,char = heapq.heappop(maxHeap)
            if not ret or ret[-1]!=char:
                #normal case, just add to the output
                ret+=char
                if negfreq < -1: heapq.heappush(maxHeap,(negfreq+1,char))
            else: # ignore the top character if prev is the same
                if not maxHeap: return ""
                nxtnegfreq,nxtchar = heapq.heappop(maxHeap)
                ret+=nxtchar
                if nxtnegfreq < -1: heapq.heappush(maxHeap,(nxtnegfreq+1,nxtchar))
                heapq.heappush(maxHeap,(negfreq,char))
        
        #if maxHeap: return ""
        
        return ret



