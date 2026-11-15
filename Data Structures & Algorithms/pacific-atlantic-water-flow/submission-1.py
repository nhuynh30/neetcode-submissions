class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        rows = len(heights)
        cols = len(heights[0])

        direction= [(-1,0), (1,0), (0,1), (0,-1)]

        def dfs(x, y, visit, prev):
            if (x,y) in visit:
                return 
            elif x<0 or x>=rows or y<0 or y>=cols:
                return 
            elif heights[x][y] <prev:
                return
            visit.add((x,y))
            for xchange, ychange in direction:
                newx = x+xchange
                newy= y+ychange
                dfs(newx, newy, visit , heights[x][y])

            return 
            

        #pacific 
        for i in range(cols):
            dfs(0, i, pacific, 0)
        
        for i in range(rows):
            dfs(i,0,pacific, 0)

        #atlantic
        for i in range(cols):
            dfs(rows-1, i, atlantic, 0)
        
        for i in range(rows):
            dfs(i, cols-1, atlantic, 0)

        res = []
        for i in range(rows):
            for j in range(cols):
                if (i,j) in pacific and (i,j) in atlantic:
                    res.append((i,j))

        return res


        



