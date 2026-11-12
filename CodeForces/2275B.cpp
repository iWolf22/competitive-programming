/*
 * Problem: 2275B - Did Not Go to Print
 * URL: https://codeforces.com/problemset/problem/2275/B
 * Rating: 800
 * Tags: data structures, implementation
 */

#include <iostream>
#include <vector>

using namespace std;

void testcase(const string &s) {
    int n = s.size();
    vector<bool> prints(n, false);
    vector<int> scans;

    auto print = [&](int i) {
             n -= 1;
        prints[i] = true;
    };

    for (int i = 0; i < s.size(); ++i) {
        const char c = s[i];
        if (c == '1') {
            scans.push_back(i);
        } else if (c == '2') {
            if (scans.empty()) {
                print(i);
            } else {
                print(scans.back());
                scans.pop_back();
            }
        } else {
            print(i);
        }
    }

    cout << n << '\n';
    for (int i = 0; i < prints.size(); ++i) {
        if (prints[i] == false) {
            cout << i + 1 << ' ';
        }
    }
    cout << '\n';
}

int main() {
    int t, n;
    string s;

    cin >> t;

    for (int i = 0; i < t; ++i) {
        cin >> n >> s;

        testcase(s);
    }
}