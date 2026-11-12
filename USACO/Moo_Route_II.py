import math
import heapq
from collections import defaultdict
from bisect import bisect_left

n, m = list(map(int, input().split()))

flights = defaultdict(list)

for _ in range(m):
    arrival_airport, arrival_time, destination_airport, destination_time = list(map(int, input().split()))
    flights[arrival_airport].append((arrival_time, destination_time, destination_airport))

for arrival_airport in flights:
    flights[arrival_airport].sort()

layovers = [0]
layovers.extend(map(int, input().split()))

distances = [math.inf] * (n + 1)
distances[1] = 0

# time at next airport, next airport
queue = [(0 - layovers[1], 1)]

while queue:
    time, airport = heapq.heappop(queue)

    if time > distances[airport]:
        continue

    next_flights = flights[airport]
    next_available_flight = bisect_left(next_flights, (time + layovers[airport], -math.inf, -math.inf))


    for i in range(next_available_flight, len(next_flights)):
        _, destination_time, destination_airport = next_flights[i]

        if destination_time < distances[destination_airport]:
            distances[destination_airport] = destination_time
            heapq.heappush(queue, (destination_time, destination_airport))

for i in range(1, n + 1):
    print(-1 if distances[i] == math.inf else distances[i])
