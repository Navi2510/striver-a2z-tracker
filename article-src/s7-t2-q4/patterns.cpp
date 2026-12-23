#include <bits/stdc++.h>
using namespace std;

vector<int> arr = {1, 2, 1};
int k = 2;

void print(const vector<int>& v) {
    cout << "[";
    for (size_t i = 0; i < v.size(); i++) cout << (i ? ", " : "") << v[i];
    cout << "]\n";
}

// Pattern 1: print ALL subsequences with sum k
void printAll(int i, vector<int>& cur, int sum) {
    if (i == (int)arr.size()) {
        if (sum == k) print(cur);
        return;
    }

    cur.push_back(arr[i]);
    printAll(i + 1, cur, sum + arr[i]);   // pick
    cur.pop_back();
    printAll(i + 1, cur, sum);   // not pick
}

// Pattern 2: print only ONE -> return true to stop the other calls
bool printOne(int i, vector<int>& cur, int sum) {
    if (i == (int)arr.size()) {
        if (sum == k) {
            print(cur);
            return true;
        }

        return false;
    }

    cur.push_back(arr[i]);
    if (printOne(i + 1, cur, sum + arr[i])) return true;   // found -> don't explore more
    cur.pop_back();
    return printOne(i + 1, cur, sum);
}

// Pattern 3: COUNT -> base case returns 1/0, add the two branches
int count(int i, int sum) {
    if (i == (int)arr.size()) return sum == k ? 1 : 0;
    return count(i + 1, sum + arr[i]) + count(i + 1, sum);
}

int main() {
    vector<int> cur;
    cout << "all:\n";
    printAll(0, cur, 0);
    cout << "one:\n";
    cur.clear();
    printOne(0, cur, 0);
    cout << "count: " << count(0, 0) << "\n";
}
