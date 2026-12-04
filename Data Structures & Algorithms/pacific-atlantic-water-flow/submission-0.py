class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()
        dirs = [[0,1],[1,0],[0,-1],[-1,0]]

        def isValid(node):
            return 0 <= node[0] < len(heights) and 0 <= node[1] < len(heights[0])

        def dfs(node, visited):
            if node in visited:
                return

            visited.add(node)
            potential_neighbors = [(node[0] + dir[0], node[1] + dir[1]) for dir in dirs]
            for neighbor in potential_neighbors:
                if isValid(neighbor) and heights[neighbor[0]][neighbor[1]] >= heights[node[0]][node[1]]:
                    dfs(neighbor, visited)

        for i in range(len(heights)):
            dfs((i, 0), pacific)
            dfs((i, len(heights[0]) - 1), atlantic)
        
        for i in range(len(heights[0])):
            dfs((0, i), pacific)
            dfs((len(heights) - 1, i), atlantic)

        return list(pacific.intersection(atlantic))