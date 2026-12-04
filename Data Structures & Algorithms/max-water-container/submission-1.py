class Solution:
    def maxArea(self, heights: List[int]) -> int:
        if len(heights)<=1: return
        maxA = 0
        l,r = 0,len(heights)-1

        while l<r:
            minh = min(heights[l],heights[r])
            maxA = max(maxA, (r-l)*minh)
            if minh == heights[l]:
                l+=1
            else:
                r-=1
        return maxA