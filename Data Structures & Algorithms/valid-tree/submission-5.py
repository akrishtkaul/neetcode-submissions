class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if len(edges) != n - 1:
            return False

        hm = defaultdict(list)
        for a, b in edges:
            hm[a].append(b)
            hm[b].append(a)

        visited = {0}
        dq = deque([0])

        while dq:
            node = dq.popleft()
            for neighbor in hm[node]:
                if neighbor in visited:
                    continue
                visited.add(neighbor)
                dq.append(neighbor)
                      
        return len(visited) == n




        

        