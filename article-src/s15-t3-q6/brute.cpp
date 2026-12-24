class Solution {
public:
    vector<int> eventualSafeNodes(vector<vector<int>>& graph) {
        int V = graph.size();
        vector<int> state(V, 0);   // 0 = unvisited, 1 = path pe / unsafe, 2 = safe

        // Step 1: har node pe DFS; cycle tak pahunche → unsafe
        for (int i = 0; i < V; i++)
            if (state[i] == 0) dfs(i, graph, state);

        // Step 3: state 2 wale safe
        vector<int> res;
        for (int i = 0; i < V; i++)
            if (state[i] == 2) res.push_back(i);
        return res;
    }

    bool dfs(int u, vector<vector<int>>& g, vector<int>& state) {
        state[u] = 1;
        for (int v : g[u]) {
            // Step 2: path pe node ya unsafe node tak pahunche → u bhi unsafe (state 1 hi rehta)
            if (state[v] == 1) return false;
            if (state[v] == 0 && !dfs(v, g, state)) return false;
        }
        state[u] = 2;   // saare raaste safe → safe
        return true;
    }
};
