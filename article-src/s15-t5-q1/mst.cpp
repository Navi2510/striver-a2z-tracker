#include <bits/stdc++.h>
using namespace std;

int findp(vector<int>& p, int x) {
    while (p[x] != x) x = p[x];
    return x;
}

// spanning tree = V − 1 edges jo saare V nodes ko jodein (cycle nahi)
bool isSpanningTree(int V, vector<array<int, 3>> chosen) {
    if ((int)chosen.size() != V - 1) return false;
    vector<int> p(V);
    iota(p.begin(), p.end(), 0);
    for (auto& e : chosen) {
        int a = findp(p, e[0]), b = findp(p, e[1]);
        if (a == b) return false;   // cycle ban gayi
        p[a] = b;
    }
    return true;   // V − 1 edges, cycle nahi → sab jude
}

int weight(vector<array<int, 3>> chosen) {
    int s = 0;
    for (auto& e : chosen) s += e[2];
    return s;
}

int main() {
    int V = 4;
    vector<array<int, 3>> a = {{0, 1, 1}, {1, 2, 2}, {2, 3, 1}};   // ek spanning tree
    vector<array<int, 3>> b = {{0, 1, 1}, {0, 2, 4}, {2, 3, 1}};   // doosra spanning tree
    vector<array<int, 3>> c = {{0, 1, 1}, {1, 2, 2}, {0, 2, 4}};   // cycle, 3 chhoot gaya
    cout << boolalpha;
    cout << "a: " << isSpanningTree(V, a) << ", weight " << weight(a) << "\n";
    cout << "b: " << isSpanningTree(V, b) << ", weight " << weight(b) << "\n";
    cout << "c: " << isSpanningTree(V, c) << "\n";
}
