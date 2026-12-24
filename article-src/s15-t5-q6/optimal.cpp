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
    int makeConnected(int n, vector<vector<int>>& connections) {
        DSU d(n);
        int extra = 0;

        // Step 1: cable already jude groups ko joda → extra (nikaal ke kahin aur laga sakte)
        for (auto& c : connections)
            if (!d.unite(c[0], c[1])) extra++;

        // Step 2: groups gino (jo khud apne root hain)
        int comps = 0;
        for (int i = 0; i < n; i++)
            if (d.find(i) == i) comps++;

        // Step 3: comps − 1 cables chahiye; extra kaafi?
        return extra >= comps - 1 ? comps - 1 : -1;
    }
};
