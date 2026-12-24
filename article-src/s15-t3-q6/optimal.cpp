class Solution {
public:
    vector<int> eventualSafeNodes(vector<vector<int>>& graph) {
        int V = graph.size();

        // Step 1: arrows ulte karo; outdegree 0 (terminal) → reversed me indegree 0
        vector<vector<int>> rev(V);
        vector<int> indeg(V, 0);
        for (int u = 0; u < V; u++)
            for (int v : graph[u]) {
                rev[v].push_back(u);
                indeg[u]++;   // u ki asli outdegree
            }

        // Step 2: Kahn — terminal nodes se shuru; jinke saare raaste safe hon wo nikalte
        queue<int> q;
        for (int i = 0; i < V; i++)
            if (indeg[i] == 0) q.push(i);
        vector<bool> safe(V, false);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            safe[u] = true;
            for (int p : rev[u])
                if (--indeg[p] == 0) q.push(p);
        }

        // Step 3: sorted safe list
        vector<int> res;
        for (int i = 0; i < V; i++)
            if (safe[i]) res.push_back(i);
        return res;
    }
};
