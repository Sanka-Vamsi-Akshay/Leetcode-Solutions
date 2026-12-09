class Solution:
    def countPairs(self, n: int, edges: list[list[int]]) -> int:
        pairs = {i : [] for i in range(n)}
        for i, j in edges:
            pairs[i].append(j)
            pairs[j].append(i)
        gVis = set()
        res = []
        for i in range(n):
            if i in gVis: continue
            vis = set()
            s = [i]
            while s:
                node = s.pop()
                if node in vis: continue
                vis.add(node)
                for c in pairs[node]: 
                    if c not in vis: s.append(c)
            res.append(len(vis))
            gVis |= vis
        tot = sum(res)
        cnt = 0
        for i in res:
            tot -= i
            cnt += (i * tot)
        return cnt