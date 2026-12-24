import java.util.*;

class Solution {
    public boolean isCyclic(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) adj.get(e[0]).add(e[1]);   // directed u → v
        boolean[] vis = new boolean[V], onPath = new boolean[V];

        // Step 1: har unvisited node se DFS
        for (int s = 0; s < V; s++) {
            if (!vis[s] && dfs(s, adj, vis, onPath)) return true;
        }
        return false;
    }

    private boolean dfs(int u, List<List<Integer>> adj, boolean[] vis, boolean[] onPath) {
        // Step 2: visited + abhi ke raaste (path) pe
        vis[u] = true;
        onPath[u] = true;

        for (int v : adj.get(u)) {
            if (!vis[v]) {
                if (dfs(v, adj, vis, onPath)) return true;
            } else if (onPath[v]) {
                return true;   // Step 3: abhi ke raaste ka node dobara → cycle
            }
        }

        // Step 4: wapas jaate raaste se hatao
        onPath[u] = false;
        return false;
    }
}
