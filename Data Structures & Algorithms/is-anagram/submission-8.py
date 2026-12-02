from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sctr = Counter(s)
        tctr = Counter(t)
        if len(sctr) != len(tctr): return False
        for sk,sv in sctr.items():
            if sk in tctr and sv == tctr[sk]:
                continue
            else: return False
        return True