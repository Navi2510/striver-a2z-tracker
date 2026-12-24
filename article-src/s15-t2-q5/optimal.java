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

        // Step 1: har component pe BFS (graph tukdon me ho sakta)
        for (int s = 0; s < V; s++) {
            if (vis[s]) continue;
            Queue<int[]> q = new LinkedList<>();   // {node, parent}
            q.add(new int[] {s, -1});
            vis[s] = true;
            while (!q.isEmpty()) {
                int[] t = q.poll();
                int u = t[0], parent = t[1];
                for (int v : adj.get(u)) {
                    if (!vis[v]) {
                        // Step 2: naya node → aage
                        vis[v] = true;
                        q.add(new int[] {v, u});
                    } else if (v != parent) {
                        // Step 3: visited aur parent nahi → dusre raaste se pahunch chuke → cycle
                        return true;
                    }
                }
            }
        }
        return false;
    }
}
