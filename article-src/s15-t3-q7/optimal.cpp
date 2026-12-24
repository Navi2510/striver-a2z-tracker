class Solution {
public:
    string findOrder(vector<string>& dict, int k) {
        // Step 1: letters = nodes; har pair of adjacent words se ek rule (arrow)
        vector<vector<int>> adj(k);
        for (size_t i = 0; i + 1 < dict.size(); i++) {
            string& a = dict[i];
            string& b = dict[i + 1];
            size_t len = min(a.size(), b.size());
            for (size_t j = 0; j < len; j++) {
                if (a[j] != b[j]) {
                    // Step 2: pehla alag letter → a ka letter pehle aata
                    adj[a[j] - 'a'].push_back(b[j] - 'a');
                    break;
                }
            }
        }

        // Step 3: letters pe topo sort (Kahn)
        int V = k;

        // Step 4: indegree = kitne arrows andar aate
        vector<int> indeg(V, 0);
        for (int u = 0; u < V; u++)
            for (int v : adj[u]) indeg[v]++;

        // Step 5: indegree 0 wale (kisi pe depend nahi) queue me
        queue<int> q;
        for (int i = 0; i < V; i++)
            if (indeg[i] == 0) q.push(i);

        // Step 6: nikaalo, order me daalo, uske arrows hatao → naye 0 queue me
        vector<int> order;
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            order.push_back(u);
            for (int v : adj[u])
                if (--indeg[v] == 0) q.push(v);
        }
        string s;
        for (int x : order) s += char('a' + x);
        return s;
    }
};
