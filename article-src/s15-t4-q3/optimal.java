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

        // Step 1: min-heap of {dist, node}
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);
        pq.add(new int[] {0, S});

        while (!pq.isEmpty()) {
            int[] t = pq.poll();
            int d = t[0], u = t[1];

            // Step 2: purani (badi) entry → skip
            if (d > dist[u]) continue;

            // Step 3: relax; chhota mila to heap me daalo
            for (int[] e : adj.get(u)) {
                if (d + e[1] < dist[e[0]]) {
                    dist[e[0]] = d + e[1];
                    pq.add(new int[] {dist[e[0]], e[0]});
                }
            }
        }
        for (int i = 0; i < V; i++)
            if (dist[i] == Integer.MAX_VALUE) dist[i] = -1;
        return dist;
    }
}
