class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        int V = numCourses;
        vector<vector<int>> adj(V);
        for (auto& p : prerequisites) adj[p[1]].push_back(p[0]);   // [a, b] → pehle b, phir a: b → a
        vector<int> state(V, 0), st;

        // Step 1: DFS; cycle → khaali array
        for (int i = 0; i < V; i++)
            if (state[i] == 0 && !dfs(i, adj, state, st)) return {};

        // Step 2: finish order ulta = course order
        reverse(st.begin(), st.end());
        return st;
    }

    // 0 = unvisited, 1 = abhi path pe, 2 = khatam
    bool dfs(int u, vector<vector<int>>& adj, vector<int>& state, vector<int>& st) {
        state[u] = 1;
        for (int v : adj[u]) {
            if (state[v] == 1) return false;   // path pe wapas → cycle
            if (state[v] == 0 && !dfs(v, adj, state, st)) return false;
        }
        state[u] = 2;
        st.push_back(u);   // finish order ka ulta = topo order
        return true;
    }
};
