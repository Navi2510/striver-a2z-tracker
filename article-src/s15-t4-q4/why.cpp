#include <bits/stdc++.h>
using namespace std;

int V = 5;
vector<array<int, 3>> edges = {{0, 1, 10}, {0, 2, 1}, {2, 3, 1}, {3, 1, 1}, {1, 4, 1}};

// relax karte waqt ginte hain kitni baar nodes nikle (pops)
int run(bool usePQ, vector<int>& dist) {
    vector<vector<pair<int, int>>> adj(V);
    for (auto& e : edges) {
        adj[e[0]].push_back({e[1], e[2]});
        adj[e[1]].push_back({e[0], e[2]});
    }
    dist.assign(V, INT_MAX);
    dist[0] = 0;
    queue<pair<int, int>> q;
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<>> pq;
    auto push = [&](pair<int, int> p) {
        usePQ ? pq.push(p) : q.push(p);
    };
    push({0, 0});
    int pops = 0;
    while (usePQ ? !pq.empty() : !q.empty()) {
        pair<int, int> t;
        if (usePQ) {
            t = pq.top();
            pq.pop();
        } else {
            t = q.front();
            q.pop();
        }
        pops++;
        if (t.first > dist[t.second]) continue;   // purani entry
        for (auto [v, w] : adj[t.second])
            if (t.first + w < dist[v]) {
                dist[v] = t.first + w;
                push({dist[v], v});
            }
    }
    return pops;
}

string show(vector<int>& d) {
    string s = "[";
    for (int i = 0; i < V; i++) s += (i ? ", " : "") + to_string(d[i]);
    return s + "]";
}

int main() {
    vector<int> d1, d2;
    int a = run(false, d1), b = run(true, d2);
    cout << "queue pops: " << a << ", dist " << show(d1) << "\n";
    cout << "pq pops: " << b << ", dist " << show(d2) << "\n";
}
