class Solution {
public:
    bool isBipartite(vector<vector<int>>& graph) {
        int n = graph.size();
        vector<int> color(n, -1);

        // Step 1: har component BFS se 2 rang me rango
        for (int s = 0; s < n; s++) {
            if (color[s] != -1) continue;
            queue<int> q;
            q.push(s);
            color[s] = 0;
            while (!q.empty()) {
                int u = q.front();
                q.pop();
                for (int v : graph[u]) {
                    if (color[v] == -1) {
                        color[v] = 1 - color[u];   // Step 2: padosi ko ulta rang
                        q.push(v);
                    } else if (color[v] == color[u]) {
                        return false;   // Step 3: padosi ka same rang → bipartite nahi
                    }
                }
            }
        }
        return true;
    }
};
