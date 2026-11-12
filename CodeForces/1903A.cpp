/*
 * Problem: 1903A - Halloumi Boxes
 * URL: https://codeforces.com/problemset/problem/1903/A
 * Rating: 800
 * Tags: brute force, greedy, sortings
 */

#include <iostream>

using namespace std;

void testcase() {
    int n, k, prev = 0, cur;

    cin >> n >> k;

    bool increasing = true;

    while (n--) {
        cin >> cur;
        if (cur < prev) increasing = false;
        prev = cur;
    }

    cout << ((increasing || k >= 2) ? "YES" : "NO") << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;

    cin >> t;

    while (t--) testcase();
    
}