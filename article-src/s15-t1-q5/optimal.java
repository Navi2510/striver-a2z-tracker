import java.util.*;

class Solution {
    public List<Integer> bfsOfGraph(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);   // undirected → dono taraf
        }

        // Step 1: 0 se shuru, visited mark karke queue me
        List<Integer> res = new ArrayList<>();
        boolean[] vis = new boolean[V];
        Queue<Integer> q = new LinkedList<>();
        q.add(0);
        vis[0] = true;

        while (!q.isEmpty()) {
            // Step 2: front nikaalo, answer me
            int u = q.poll();
            res.add(u);

            // Step 3: unvisited neighbours → visited + queue (dobara na aayein)
            for (int v : adj.get(u)) {
                if (!vis[v]) {
                    vis[v] = true;
                    q.add(v);
                }
            }
        }
        return res;
    }
}
