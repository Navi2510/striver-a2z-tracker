import java.util.*;

class Solution {
    public List<Integer> dfsOfGraph(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);   // undirected → dono taraf
        }
        List<Integer> res = new ArrayList<>();
        boolean[] vis = new boolean[V];
        dfs(0, adj, vis, res);
        return res;
    }

    private void dfs(int u, List<List<Integer>> adj, boolean[] vis, List<Integer> res) {
        // Step 1: node visit karo
        vis[u] = true;
        res.add(u);

        // Step 2: pehla unvisited neighbour → poora gehraai tak, phir agla
        for (int v : adj.get(u)) {
            if (!vis[v]) dfs(v, adj, vis, res);
        }
    }
}
