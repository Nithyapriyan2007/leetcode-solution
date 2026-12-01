from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree = [0] * numCourses

        adj = [[] for _ in range(numCourses)]

        for v, u in prerequisites:
            indegree[v] += 1
            adj[u].append(v)

        queue = deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        count = 0

        while queue:
            u = queue.popleft()
            count += 1

            for v in adj[u]:
                indegree[v] -= 1

                if indegree[v] == 0:
                    queue.append(v)

        return count == numCourses