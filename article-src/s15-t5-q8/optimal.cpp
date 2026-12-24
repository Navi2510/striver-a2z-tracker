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
    vector<vector<string>> accountsMerge(vector<vector<string>>& accounts) {
        int n = accounts.size();
        DSU d(n);

        // Step 1: email → pehla account jisme dikha; dobara dikhe to dono accounts jodo
        unordered_map<string, int> owner;
        for (int i = 0; i < n; i++) {
            for (int j = 1; j < (int)accounts[i].size(); j++) {
                const string& mail = accounts[i][j];
                if (owner.count(mail)) d.unite(i, owner[mail]);
                else owner[mail] = i;
            }
        }

        // Step 2: har email apne account ke root ke paas
        map<int, vector<string>> group;
        for (auto& [mail, acc] : owner) group[d.find(acc)].push_back(mail);

        // Step 3: emails sort, aage naam
        vector<vector<string>> res;
        for (auto& [root, mails] : group) {
            sort(mails.begin(), mails.end());
            vector<string> row = {accounts[root][0]};
            row.insert(row.end(), mails.begin(), mails.end());
            res.push_back(row);
        }
        return res;
    }
};
