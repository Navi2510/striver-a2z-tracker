class Solution {
public:
    vector<int> findOrder(int numCourses, vector<vector<int>>& prerequisites) {
        int V = numCourses;
        vector<vector<int>> adj(V);
        for (auto& p : prerequisites) adj[p[1]].push_back(p[0]);   // [a, b] → pehle b, phir a: b → a

        // Step 1: indegree = kitne arrows andar aate
        vector<int> indeg(V, 0);
        for (int u = 0; u < V; u++)
            for (int v : adj[u]) indeg[v]++;

        // Step 2: indegree 0 wale (kisi pe depend nahi) queue me
        queue<int> q;
        for (int i = 0; i < V; i++)
            if (indeg[i] == 0) q.push(i);

        // Step 3: nikaalo, order me daalo, uske arrows hatao → naye 0 queue me
        vector<int> order;
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            order.push_back(u);
            for (int v : adj[u])
                if (--indeg[v] == 0) q.push(v);
        }

        // Step 4: sab aaye → order; warna cycle → khaali
        if ((int)order.size() < V) return {};
        return order;
    }
};
