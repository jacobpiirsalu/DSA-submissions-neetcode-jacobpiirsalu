from collections import deque
class Solution:
    def shortestBridge(self, grid: List[List[int]]) -> int:
        N = len(grid)
        def bfs(ix,iy):
            q = deque([[ix,iy]])

            while q:
                ix,iy = q.pop()
                grid[ix][iy] = 2
                nei = [[ix-1,iy],[ix+1,iy],[ix,iy+1],[ix,iy-1]]
                nei=list(filter(
                    lambda x: 0<=x[0]<N and 0<=x[1]<N 
                    and grid[x[0]][x[1]]==1
                ,nei))
                #print(nei)
                for ni in nei:
                    q.appendleft(ni)
                    



        #use BFS to change the 2nd island to 2s
        exit = False
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 and not exit:
                    bfs(r,c)
                    exit=True
        
        #print(grid)
        
        minDist = float('inf')
        visited = {}
            
        def bfs2(ix,iy):
            nonlocal minDist
            nonlocal visited
            q = deque([[ix,iy,0]])
            while q:
                ix,iy,layer = q.pop()
                if layer>=minDist:
                    continue
                if (ix,iy) in visited and layer>=visited[(ix,iy)]:
                    continue

                visited[(ix,iy)] = layer
                # if grid[ix][iy] == 2:
                #     #print(minDist)
                #     minDist = min(minDist, layer)
                #     return

                nei = [[ix-1,iy],[ix+1,iy],[ix,iy+1],[ix,iy-1]]
                finished = list(filter(lambda x: 0<=x[0]<N and 0<=x[1]<N and grid[x[0]][x[1]]==2,nei))
                #print(finished)
                if finished:
                    minDist = min(minDist, layer)
                    return

                nei=list(filter(
                    lambda x: 0<=x[0]<N and 0<=x[1]<N 
                    and grid[x[0]][x[1]]!=1 and (
                        (x[0],x[1]) not in visited or layer+1<visited[(x[0],x[1])]
                    )
                ,nei))
                for ni in nei:
                    r,c=ni
                    q.appendleft([r,c,layer+1])
        
        #use bfs to calculate the min distance from 1 -> 2       
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 and (r,c) not in visited:
                    bfs2(r,c) #side effect: updates minDist
        return minDist

