/*
 * Problem: 2269A - SauSaGe Bank
 * URL: https://codeforces.com/problemset/problem/2269/A
 * Rating: 800
 * Tags: greedy, math
 */

#include <iostream>
#include <cmath>

using namespace std;

int main() {
    int t, n, k, result;

    cin >> t;
    
    for (int i = 0; i < t; ++i) {
        cin >> n >> k;

        result = 2 * (k - 1) + pow(2, (1 + n - k));

        cout << result << endl;
    }
} 