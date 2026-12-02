
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if len(strs)==1: return [strs]
        #print(sorted(strs[0]))
        hmap = {}
        for s in strs:
            if ''.join(sorted(s)) not in hmap:
                hmap[''.join(sorted(s))]=[s]
            else:
                hmap[''.join(sorted(s))].append(s)
        
        ret = []
        for k,v in hmap.items():
            ret.append(v)
        return ret