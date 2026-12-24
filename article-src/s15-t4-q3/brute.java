import java.util.*;

class Solution {
    public int[] dijkstra(int V, int[][] edges, int S) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[] {e[1], e[2]});
            adj.get(e[1]).add(new int[] {e[0], e[2]});   // undirected
        }
        int[] dist = new int[V];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[S] = 0;
        boolean[] done = new boolean[V];

        for (int k = 0; k < V; k++) {
            // Step 1: jo node final nahi, unme sabse chhoti dist wala (O(V) scan)
            int u = -1;
            for (int i = 0; i < V; i++)
                if (!done[i] && dist[i] != Integer.MAX_VALUE && (u == -1 || dist[i] < dist[u])) u = i;
            if (u == -1) break;
            done[u] = true;   // ab iski dist pakki

            // Step 2: padosiyon ko relax
            for (int[] e : adj.get(u))
                if (dist[u] + e[1] < dist[e[0]]) dist[e[0]] = dist[u] + e[1];
        }
        for (int i = 0; i < V; i++)
            if (dist[i] == Integer.MAX_VALUE) dist[i] = -1;
        return dist;
    }
}
