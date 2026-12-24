class Solution {
public:
    vector<int> articulationPoints(int V, vector<vector<int>>& edges) {
        vector<vector<int>> adj(V);
        for (auto& e : edges) {
            adj[e[0]].push_back(e[1]);
            adj[e[1]].push_back(e[0]);   // undirected → dono taraf
        }
        int base = count(V, adj, -1);
        vector<int> res;

        // Step 1: har node hata ke components gino; badh gaye → articulation point
        for (int x = 0; x < V; x++)
            if (count(V, adj, x) > base) res.push_back(x);
        if (res.empty()) res.push_back(-1);
        return res;
    }

    // removed node ko chhod ke components
    int count(int V, vector<vector<int>>& adj, int removed) {
        vector<bool> vis(V, false);
        int c = 0;
        for (int i = 0; i < V; i++) {
            if (i == removed || vis[i]) continue;
            c++;
            stack<int> st;
            st.push(i);
            vis[i] = true;
            while (!st.empty()) {
                int u = st.top();
                st.pop();
                for (int v : adj[u])
                    if (v != removed && !vis[v]) {
                        vis[v] = true;
                        st.push(v);
                    }
            }
        }
        return c;
    }
};
