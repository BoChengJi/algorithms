def activity_selection(start, finish):
    selected = []
    last_finish = 0
    for s, f in sorted(zip(start, finish), key=lambda x: x[1]):
        if s >= last_finish:
            selected.append((s, f))
            last_finish = f
    return selected

def prim_mst(graph):
    import heapq
    start_node = list(graph.keys())[0]
    visited = set([start_node])
    edges = [(cost, start_node, to) for to, cost in graph[start_node].items()]
    heapq.heapify(edges)
    mst = []
    while edges:
        cost, frm, to = heapq.heappop(edges)
        if to not in visited:
            visited.add(to)
            mst.append((frm, to, cost))
            for nxt, c in graph[to].items():
                if nxt not in visited:
                    heapq.heappush(edges, (c, to, nxt))
    return mst

def kruskal_mst(edges, n):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        rootA = find(a)
        rootB = find(b)
        if rootA == rootB:
            return False
        parent[rootB] = rootA
        return True

    mst = []
    edges.sort(key=lambda x: x[2])
    for u, v, w in edges:
        if union(u, v):
            mst.append((u, v, w))
    return mst

def coin_change_greedy(coins, amount):
    coins.sort(reverse=True)
    count = 0
    for c in coins:
        if amount <= 0:
            break
        use = amount // c
        count += use
        amount -= use * c
    if amount != 0:
        return -1
    return count
