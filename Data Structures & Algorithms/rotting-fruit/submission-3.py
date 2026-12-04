class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        dirs = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        visited = set()
        fruits = set()

        def valid(node):
            return 0 <= node[0] < len(grid) and 0 <= node[1] < len(grid[0]) and node not in visited

        queue = deque()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    visited.add((i,j))
                    queue.append([(i,j), 0])
                    fruits.add((i,j))
                if grid[i][j] == 1:
                    fruits.add((i,j))
        res = 0

        while queue:
            curr, steps = queue.popleft()
            
            res = max(res, steps)
            potential_neighbors = [(curr[0] + dir[0], curr[1] + dir[1]) for dir in dirs]

            for nei in potential_neighbors:
                if valid(nei) and grid[nei[0]][nei[1]] == 1:
                    visited.add(nei)
                    queue.append([nei, steps + 1])

        return res if fruits == visited else -1
