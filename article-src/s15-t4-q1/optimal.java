import java.util.*;

class Solution {
    public int[] shortestPath(int[][] edges, int n, int src) {
        int V = n;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);   // undirected → dono taraf
        }

        // Step 1: dist = ∞ (−1), src = 0
        int[] dist = new int[V];
        Arrays.fill(dist, -1);
        dist[src] = 0;

        // Step 2: BFS → har edge 1 ka, to pehli baar pahunchna = shortest
        Queue<Integer> q = new LinkedList<>();
        q.add(src);
        while (!q.isEmpty()) {
            int u = q.poll();
            for (int v : adj.get(u)) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    q.add(v);
                }
            }
        }
        return dist;
    }
}
