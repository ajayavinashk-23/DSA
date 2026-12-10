class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for a,b in prerequisites:
            graph[b].append(a)
        state = [0]*numCourses
        def dfs(node):
            if state[node]==1:
                return False
            if state[node]==2:
                return True
            state[node]=1
            for neighbours in graph[node]:
                if not dfs(neighbours):
                    return False

            state[node]=2
            return True
        for i in range(numCourses):
            if state[i]==0:
                if not dfs(i):
                    return False
        return True





        
        