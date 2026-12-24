#include <bits/stdc++.h>
using namespace std;

int parent_[8], rank_[8];

int findp(int x) {
    if (parent_[x] == x) return x;
    return parent_[x] = findp(parent_[x]);   // path compression
}

// chhoti rank wala root, badi rank wale ke neeche; barabar → rank + 1
void unionByRank(int u, int v) {
    int a = findp(u), b = findp(v);
    if (a == b) return;
    if (rank_[a] < rank_[b]) parent_[a] = b;
    else if (rank_[b] < rank_[a]) parent_[b] = a;
    else {
        parent_[b] = a;
        rank_[a]++;
    }
}

int main() {
    for (int i = 1; i <= 7; i++) parent_[i] = i;
    unionByRank(1, 2);
    unionByRank(2, 3);
    unionByRank(4, 5);
    unionByRank(6, 7);
    unionByRank(5, 6);
    cout << boolalpha;
    cout << "3 and 7 same? " << (findp(3) == findp(7)) << "\n";
    unionByRank(3, 7);
    cout << "3 and 7 same? " << (findp(3) == findp(7)) << "\n";
    cout << "root of 7: " << findp(7) << "\n";
}
