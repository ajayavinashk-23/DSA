class Solution:
    def longestCycle(self, edges: list[int]) -> int:
        n = len(edges)
        answer=-1
        visited = set()
        for i in range(n):
            if i in visited:
                continue
            current = i
            steps = {}
            step = 0
            while current!=-1 and current not in visited:
                visited.add(current)
                steps[current] = step
                step+=1
                current = edges[current]
            if current in steps:
                length = step - steps[current]
                answer = max(answer,length)

        return answer


        