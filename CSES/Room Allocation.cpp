#include <algorithm>
#include <iostream>
#include <queue>
#include <vector>

using namespace std;

struct Customer {
    int arrival;
    int departure;
    int i;

    Customer(int a, int b, int i) : arrival(a), departure(b), i{i} {}
};

struct BookedRoom {
    int departure;
    int room_number;

    BookedRoom(int d, int r) : departure(d), room_number(r) {}
};

struct DepartureMinHeap {
    bool operator()(const BookedRoom &a, const BookedRoom &b) {
        return a.departure > b.departure;
    }
};

int main() {
    int n, a, b;
    vector<Customer> customers;

    priority_queue<BookedRoom, vector<BookedRoom>, DepartureMinHeap> used_rooms;
    vector<int> available_rooms;
    vector<int> room_assignments;

    cin >> n;
    customers.reserve(n);
    room_assignments.resize(n);

    for (int i = 0; i < n; ++i) {
        cin >> a >> b;
        customers.emplace_back(a, b, i);
    }

    sort(customers.begin(), customers.end(),
         [](const Customer &a, const Customer &b) {
             return a.arrival < b.arrival;
         });

    for (const auto &[arrival, departure, i] : customers) {
        while (!used_rooms.empty() && arrival > used_rooms.top().departure) {
            available_rooms.push_back(used_rooms.top().room_number);
            used_rooms.pop();
        }

        if (available_rooms.size() == 0)
            available_rooms.push_back(used_rooms.size() + 1);

        used_rooms.emplace(departure, available_rooms.back());
        room_assignments[i] = available_rooms.back();
        available_rooms.pop_back();
    }

    cout << used_rooms.size() + available_rooms.size() << '\n';
    for (int room : room_assignments)
        cout << room << ' ';
    cout << '\n';
}