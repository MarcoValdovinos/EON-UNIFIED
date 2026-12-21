# EON 0.3 - Detector de ciclos. Marca ciclo, no declara falso.
def find_cycles(edges: list[dict]) -> list[list[str]]:
    # Grafo: from -> depends_on
    adj = {}
    for e in edges:
        adj.setdefault(e["from"], []).append(e["depends_on"])
    cycles=[]
    visited=set()
    stack=[]
    def dfs(node, path):
        if node in path:
            idx = path.index(node)
            cycles.append(path[idx:] + [node])
            return
        if node in visited:
            return
        visited.add(node)
        path.append(node)
        for nxt in adj.get(node, []):
            dfs(nxt, path[:])
        path.pop()
    for n in list(adj.keys()):
        dfs(n, [])
    # Quita duplicados por orden
    uniq=[]
    seen=set()
    for c in cycles:
        key=tuple(sorted(c))
        if key not in seen:
            seen.add(key); uniq.append(c)
    return uniq
