import java.util.*;

class Solution {
    private int timer = 0;

    public List<Integer> articulationPoints(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);   // undirected → dono taraf
        }
        int[] tin = new int[V], low = new int[V];
        boolean[] vis = new boolean[V], mark = new boolean[V];
        for (int i = 0; i < V; i++)
            if (!vis[i]) dfs(i, -1, adj, vis, tin, low, mark);

        // Step 4: marked nodes sorted; koi nahi → [-1]
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < V; i++)
            if (mark[i]) res.add(i);
        if (res.isEmpty()) res.add(-1);
        return res;
    }

    private void dfs(int u, int parent, List<List<Integer>> adj, boolean[] vis, int[] tin, int[] low, boolean[] mark) {
        vis[u] = true;
        tin[u] = low[u] = ++timer;
        int children = 0;
        for (int v : adj.get(u)) {
            if (v == parent) continue;
            if (!vis[v]) {
                dfs(v, u, adj, vis, tin, low, mark);
                low[u] = Math.min(low[u], low[v]);

                // Step 1: v ka subtree u se upar nahi ja sakta → u hatao to wo kat jaata (root nahi ho to)
                if (low[v] >= tin[u] && parent != -1) mark[u] = true;
                children++;
            } else {
                // Step 2: back edge → tin se low update
                low[u] = Math.min(low[u], tin[v]);
            }
        }

        // Step 3: root tabhi AP jab DFS tree me 2+ bachche
        if (parent == -1 && children > 1) mark[u] = true;
    }
}
