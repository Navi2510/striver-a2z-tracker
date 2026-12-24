import java.util.*;

class Solution {
    public int makeConnected(int n, int[][] connections) {
        // Step 1: n nodes jodne ko kam se kam n − 1 cables chahiye
        if (connections.length < n - 1) return -1;
        int V = n;
        int[][] edges = connections;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);   // undirected → dono taraf
        }

        // Step 2: components gino (DFS); har extra component ko ek cable
        boolean[] vis = new boolean[V];
        int comps = 0;
        for (int i = 0; i < V; i++) {
            if (!vis[i]) {
                comps++;
                dfs(i, adj, vis);
            }
        }
        return comps - 1;
    }

    private void dfs(int u, List<List<Integer>> adj, boolean[] vis) {
        vis[u] = true;
        for (int v : adj.get(u))
            if (!vis[v]) dfs(v, adj, vis);
    }
}
