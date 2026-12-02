"""Verify graphs.txt: each line "g r m n graph6". Checks that the graph has n vertices, that the set of
vertex degrees is exactly {r, m} (both occur), and that the girth is exactly g (BFS from every vertex).
Standard library only. Prints the previous published upper bound on n({r,m};g) for comparison."""
from collections import deque
PUB = {(7, 4, 5): 96, (7, 4, 7): 142, (7, 4, 9): 191, (7, 4, 11): 242, (7, 4, 13): 268, (7, 5, 6): 240, (7, 5, 7): 290}
def g6decode(s):
    d = [ord(c) - 63 for c in s.strip()]
    if d[0] < 63: n, p = d[0], 1
    else: n, p = (d[1] << 12) | (d[2] << 6) | d[3], 4
    bits = [(x >> k) & 1 for x in d[p:] for k in range(5, -1, -1)]
    E = []; i = 0
    for j in range(1, n):
        for a in range(j):
            if bits[i]: E.append((a, j))
            i += 1
    return n, E
def girth(n, adj):
    best = None
    for s in range(n):
        dist = [-1] * n; parent = [-1] * n; dist[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if dist[w] < 0:
                    dist[w] = dist[u] + 1; parent[w] = u; q.append(w)
                elif parent[u] != w:
                    c = dist[u] + dist[w] + 1
                    if best is None or c < best: best = c
    return best
allok = True
for line in open('graphs.txt'):
    if line.startswith('#') or not line.strip(): continue
    g, r, m, n, s = line.split(); g, r, m, n = int(g), int(r), int(m), int(n)
    nn, E = g6decode(s)
    adj = [[] for _ in range(nn)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    degs = sorted(set(len(x) for x in adj))
    gg = girth(nn, adj)
    ok = nn == n and degs == [r, m] and gg == g
    allok &= ok
    print(f'n({{{r},{m}}};{g}) <= {n}: order {nn}, degrees {degs}, girth {gg}: {"OK" if ok else "FAIL"}   (previous upper bound {PUB[(g, r, m)]})')
print('ALL OK' if allok else 'SOME FAILED')
