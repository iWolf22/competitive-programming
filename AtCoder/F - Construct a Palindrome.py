import math
from collections import defaultdict, deque

N, M = list(map(int, input().split()))

graph = defaultdict(lambda: defaultdict(set))
edges = set()

for _ in range(M):
    a, b, c = input().split()
    a, b = int(a), int(b)

    graph[a][c].add(b)
    graph[b][c].add(a)

    edges.add((a, b))
    edges.add((b, a))

def reached_palindrome(node):
    if node[0] == node[1]:
        return 0
    elif node in edges:
        return 1
    else:
        return None

def bfs():
    start = (1, N)
    res = reached_palindrome(start)
    if res != None:
        return res

    q = deque([start])
    v = {start}

    c = 0

    while q:
        c += 2
        level_min = math.inf
        for _ in range(len(q)):
            v1, v2 = q.popleft()
            for k1 in graph[v1]:
                for k2 in graph[v2]:
                    if k1 == k2:
                        for n1 in graph[v1][k1]:
                            for n2 in graph[v2][k2]:
                                next = (n1, n2)

                                if next not in v:
                                    res = reached_palindrome(next)
                                    if res is not None:
                                        level_min = min(level_min, c + res)
                                    else:
                                        v.add(next)
                                        q.append(next)
        if level_min != math.inf:
            return level_min
    return -1

print(bfs())
