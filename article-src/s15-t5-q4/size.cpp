#include <bits/stdc++.h>
using namespace std;

int parent_[8], size_[8];

int findp(int x) {
    if (parent_[x] == x) return x;
    return parent_[x] = findp(parent_[x]);   // path compression
}

// chhota group (kam size) bade group ke neeche; size jod do
void unionBySize(int u, int v) {
    int a = findp(u), b = findp(v);
    if (a == b) return;
    if (size_[a] < size_[b]) {
        parent_[a] = b;
        size_[b] += size_[a];
    } else {
        parent_[b] = a;
        size_[a] += size_[b];
    }
}

int main() {
    for (int i = 1; i <= 7; i++) {
        parent_[i] = i;
        size_[i] = 1;
    }
    unionBySize(1, 2);
    unionBySize(2, 3);
    unionBySize(4, 5);
    unionBySize(6, 7);
    unionBySize(5, 6);
    cout << boolalpha;
    cout << "3 and 7 same? " << (findp(3) == findp(7)) << "\n";
    unionBySize(3, 7);
    cout << "3 and 7 same? " << (findp(3) == findp(7)) << "\n";
    cout << "root of 7: " << findp(7) << "\n";
}
