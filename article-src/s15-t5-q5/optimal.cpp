struct DSU {
    vector<int> parent, size;

    DSU(int n) : parent(n), size(n, 1) {
        for (int i = 0; i < n; i++) parent[i] = i;
    }

    // root dhoondo + path compression (raaste ke sab seedha root se jud jaate)
    int find(int x) {
        if (parent[x] == x) return x;
        return parent[x] = find(parent[x]);
    }

    // chhota group bade ke neeche; pehle se same group → false
    bool unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (size[a] < size[b]) swap(a, b);
        parent[b] = a;
        size[a] += size[b];
        return true;
    }
};

class Solution {
public:
    int spanningTree(int V, vector<vector<int>>& edges) {
        // Step 1: edges weight ke hisaab se sort (sasta pehle)
        vector<vector<int>> es = edges;
        sort(es.begin(), es.end(), [](auto& a, auto& b) {
            return a[2] < b[2];
        });

        // Step 2: har edge: alag groups jodta → lo; same group → cycle, chhodo
        DSU d(V);
        int sum = 0;
        for (auto& e : es)
            if (d.unite(e[0], e[1])) sum += e[2];
        return sum;
    }
};
