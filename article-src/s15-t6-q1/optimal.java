import java.util.*;

class Solution {
    private int timer = 0;

    public List<List<Integer>> criticalConnections(int n, List<List<Integer>> connections) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (List<Integer> c : connections) {
            adj.get(c.get(0)).add(c.get(1));
            adj.get(c.get(1)).add(c.get(0));
        }

        // Step 1: tin = DFS me pahunchne ka time, low = subtree se (parent edge chhod ke) sabse chhota tin
        int[] tin = new int[n], low = new int[n];
        boolean[] vis = new boolean[n];
        List<List<Integer>> res = new ArrayList<>();
        for (int i = 0; i < n; i++)
            if (!vis[i]) dfs(i, -1, adj, vis, tin, low, res);
        return res;
    }

    private void dfs(int u, int parent, List<List<Integer>> adj, boolean[] vis, int[] tin, int[] low, List<List<Integer>> res) {
        vis[u] = true;
        tin[u] = low[u] = ++timer;
        for (int v : adj.get(u)) {
            if (v == parent) continue;
            if (!vis[v]) {
                dfs(v, u, adj, vis, tin, low, res);
                low[u] = Math.min(low[u], low[v]);

                // Step 2: v ka subtree u ya usse upar nahi pahunch sakta → u–v bridge
                if (low[v] > tin[u]) res.add(Arrays.asList(u, v));
            } else {
                // Step 3: back edge → u upar wale node tak pahunch sakta
                low[u] = Math.min(low[u], tin[v]);
            }
        }
    }
}
