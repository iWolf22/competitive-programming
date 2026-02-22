import heapq

num_rooms = int(input())
dates = []

for _ in range(num_rooms):
    dates.append(list(map(int, input().split())))

dates.sort()

used_rooms = []
available_rooms = []
room_assignments = []

for arrival, departure in dates:
    while used_rooms and arrival > used_rooms[0][0]:
        _, room_number = heapq.heappop(used_rooms)
        available_rooms.append(room_number)

    if not available_rooms:
        available_rooms.append(len(used_rooms) + 1)

    room_number = available_rooms.pop()
    heapq.heappush(used_rooms, (departure, room_number))
    room_assignments.append(room_number)

print(len(used_rooms) + len(available_rooms))
print(*room_assignments)
