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
    int removeStones(vector<vector<int>>& stones) {
        // Step 1: rows aur columns ko nodes banao: row r → r, column c → maxRow + 1 + c
        int maxRow = 0, maxCol = 0;
        for (auto& s : stones) {
            maxRow = max(maxRow, s[0]);
            maxCol = max(maxCol, s[1]);
        }
        DSU d(maxRow + maxCol + 2);
        unordered_set<int> used;

        // Step 2: har stone apni row aur column ko jodta
        for (auto& s : stones) {
            int r = s[0], c = maxRow + 1 + s[1];
            d.unite(r, c);
            used.insert(r);
            used.insert(c);
        }

        // Step 3: groups = used nodes me alag roots
        int comps = 0;
        for (int x : used)
            if (d.find(x) == x) comps++;
        return (int)stones.size() - comps;
    }
};
