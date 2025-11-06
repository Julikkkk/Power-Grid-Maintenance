from typing import List

class Solution:
    def powerStationQueries(self, c: int, connections: List[List[int]], queries: List[List[int]]) -> List[int]:
        parent = list(range(c + 1))
        rank = [0] * (c + 1)
        
        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        def union(x: int, y: int):
            px, py = find(x), find(y)
            if px == py:
                return
            if rank[px] < rank[py]:
                parent[px] = py
            elif rank[px] > rank[py]:
                parent[py] = px
            else:
                parent[py] = px
                rank[px] += 1
        
        for u, v in connections:
            union(u, v)
        
        ever_off = set()
        for tp, x in queries:
            if tp == 2:
                ever_off.add(x)
        
        min_online = [float('inf')] * (c + 1)
        
        for i in range(1, c + 1):
            if i not in ever_off:
                root = find(i)
                min_online[root] = min(min_online[root], i)
        
        answers = []
        
        for tp, x in reversed(queries):
            if tp == 2:
                root = find(x)
                min_online[root] = min(min_online[root], x)
            else:
                root = find(x)
                best = min_online[root]
                answers.append(-1 if best == float('inf') else best)
        
        answers.reverse()
        return answers
