'''
Elevator system

Controller

Elevator

Requests
'''

from dataclasses import dataclass
from enum import Enum
import heapq
import math

class ElevatorController:
    def __init__(self, elevators, floors):
        self.elevators = [Elevator(i) for i in range(elevators)]

    def request_direction(self, floor, direction):
        closest_e = None
        closest = math.inf
        incoming_closest_e = None
        incoming_closest = math.inf

        for elevator in self.elevators:
            dist = abs(floor - elevator.floor)

            if dist < closest:
                closest = dist
                closest_e = elevator
            if (
                dist < incoming_closest and
                (
                    floor > elevator.floor and elevator.direction != Direction.DOWN and direction == Direction.UP or
                    floor < elevator.floor and elevator.direction != Direction.UP and direction == Direction.DOWN or
                    elevator.direction == Direction.STATIONARY
                )
            ):
                incoming_closest = dist
                incoming_closest_e = elevator

        if incoming_closest_e is None:
            closest_e.request(floor)
        else:
            incoming_closest_e.request(floor)

    def request_floor(self, elevator, floor):
        self.elevators[elevator].request(floor)

    def tick(self):
        for elevator in self.elevators:
            elevator.tick()
            print(elevator.id, elevator.floor, elevator.direction)
        print()


# self.floor 1 -> 2

class Elevator:
    def __init__(self, id):
        self.id = id
        self.requests_above = []
        self.requests_below = []
        self.floor = 0
        self.direction = Direction.STATIONARY

    def tick(self):
        def change_direction():
            if self.requests_above:
                self.direction = Direction.UP
            elif self.requests_below:
                self.direction = Direction.DOWN
            else:
                self.direction = Direction.STATIONARY

        if self.direction == Direction.STATIONARY:
            if self.requests_above and self.requests_above[0] == self.floor:
                pass
            else:
                change_direction()
        elif self.direction == Direction.UP:
            if not self.requests_above:
                change_direction()
        else:
            if not self.requests_below:
                change_direction()

        self.floor += self.direction.value

        while self.requests_above and self.floor == self.requests_above[0]:
            heapq.heappop(self.requests_above)
            print(f"Elevator {self.id} opens doors on floor {self.floor}")
        while self.requests_below and self.floor == -self.requests_below[0]:
            heapq.heappop(self.requests_below)
            print(f"Elevator {self.id} opens doors on floor {self.floor}")

    def request(self, floor):
        print(f"Elevator {self.id} requested for floor {floor}")
        if self.direction == Direction.UP:
            if floor > self.floor:
                heapq.heappush(self.requests_above, floor)
            else:
                heapq.heappush(self.requests_below, -floor)
        else:
            if floor < self.floor:
                heapq.heappush(self.requests_below, -floor)
            else:
                heapq.heappush(self.requests_above, floor)
            
class Direction(Enum):
    UP = 1
    STATIONARY = 0
    DOWN = -1

e = ElevatorController(3, 0)

e.tick()

e.request_direction(5, Direction.UP)

e.tick()
e.tick()
e.tick()
e.tick()
e.tick()
e.tick()
e.tick()
e.tick()
e.tick()

e.request_direction(5, Direction.UP)

e.tick()
e.tick()
e.tick()

e.request_direction(1, Direction.UP)
e.request_direction(4, Direction.UP)

e.tick()
e.tick()
e.tick()
e.tick()
