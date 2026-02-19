from collections import defaultdict, deque

N, M = list(map(int, input().split()))

E = []

for i in range(M):
    E.append(input().split())
    E[i][0], E[i][1] = int(E[i][0]), int(E[i][1])

G = defaultdict(set)

for i in range(M):
    a, b = E[i][0], E[i][1]
    G[(a, b)].add((b, a))
    G[(b, a)].add((a, b))
    G[(a, a)].add((b, b))
    G[(b, b)].add((a, a))

for i in range(M - 1):
    for j in range(i + 1, M):
        if E[i][2] == E[j][2]:
            G[(E[i][0], E[j][0])].add((E[i][1], E[j][1]))
            G[(E[i][1], E[j][1])].add((E[i][0], E[j][0]))
            G[(E[j][0], E[i][0])].add((E[j][1], E[i][1]))
            G[(E[j][1], E[i][1])].add((E[j][0], E[i][0]))

            G[(E[i][0], E[j][1])].add((E[i][1], E[j][0]))
            G[(E[i][1], E[j][0])].add((E[i][0], E[j][1]))
            G[(E[j][1], E[i][0])].add((E[j][0], E[i][1]))
            G[(E[j][0], E[i][1])].add((E[j][1], E[i][0]))


E = {(a, b) for a, b, _ in E}

def reached_palindrome(n):
    if n[0] == n[1]:
        return 0
    elif n in E or (n[1], n[0]) in E:
        return 1
    else:
        return None

def bfs():
    start = (1, N)
    res = reached_palindrome(start)
    if res != None:
        return res

    
    Q = deque([start])
    V = {start}

    c = 0

    while Q:
        c += 2
        for _ in range(len(Q)):
            f = Q.popleft()
            for n in G[f]:
                if n not in V:
                    res = reached_palindrome(n)
                    if res != None:
                        return c + res

                    V.add(n)
                    Q.append(n)
    return -1

print(bfs())
