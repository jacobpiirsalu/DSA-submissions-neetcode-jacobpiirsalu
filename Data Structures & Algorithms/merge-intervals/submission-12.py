class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals)==1:
            return intervals
        intervals.sort()
        ret = [intervals[0]]

        for i in range(1,len(intervals)):
            start1,end1 = ret[-1]
            start2,end2 = intervals[i]
            if start2<=end1:
                ret[-1]=[start1, max(end1,end2)]
            else:
                ret.append([start2,end2])
        
        return ret