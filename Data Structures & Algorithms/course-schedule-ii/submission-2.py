class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        adjList = defaultdict(list)
        inDegree = [0] * numCourses

        for prereq in prerequisites:
            adjList[prereq[1]].append(prereq[0])
            inDegree[prereq[0]] += 1

        queue = deque([i for i in range(numCourses) if inDegree[i] == 0])
        while queue:
            curr = queue.popleft()
            for nei in adjList[curr]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    queue.append(nei)

            res.append(curr)

        if len(res) != numCourses:
            return []

        return res

        
