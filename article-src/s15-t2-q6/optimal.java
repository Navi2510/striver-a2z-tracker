import java.util.*;

class Solution {
    public boolean isCycle(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);   // undirected → dono taraf
        }
        boolean[] vis = new boolean[V];

        // Step 1: har component pe DFS
        for (int s = 0; s < V; s++) {
            if (!vis[s] && dfs(s, -1, adj, vis)) return true;
        }
        return false;
    }

    private boolean dfs(int u, int parent, List<List<Integer>> adj, boolean[] vis) {
        vis[u] = true;
        for (int v : adj.get(u)) {
            if (!vis[v]) {
                // Step 2: naya node → andar jao; wahan cycle mili to upar batao
                if (dfs(v, u, adj, vis)) return true;
            } else if (v != parent) {
                // Step 3: visited aur parent nahi → cycle
                return true;
            }
        }
        return false;
    }
}
