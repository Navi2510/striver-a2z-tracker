import java.util.*;

class Solution {
    public int findTheCity(int n, int[][] edges, int distanceThreshold) {
        int V = n;
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[] {e[1], e[2]});
            adj.get(e[1]).add(new int[] {e[0], e[2]});   // undirected
        }
        int best = -1, bestCount = Integer.MAX_VALUE;

        // Step 1: har city se Dijkstra
        for (int s = 0; s < n; s++) {
            int[] dist = new int[n];
            Arrays.fill(dist, Integer.MAX_VALUE);
            dist[s] = 0;
            PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);
            pq.add(new int[] {0, s});
            while (!pq.isEmpty()) {
                int[] t = pq.poll();
                if (t[0] > dist[t[1]]) continue;
                for (int[] e : adj.get(t[1]))
                    if (t[0] + e[1] < dist[e[0]]) {
                        dist[e[0]] = t[0] + e[1];
                        pq.add(new int[] {dist[e[0]], e[0]});
                    }
            }

            // Step 2: threshold ke andar kitne; kam (ya barabar aur bada index) → answer
            int cnt = 0;
            for (int j = 0; j < n; j++)
                if (j != s && dist[j] <= distanceThreshold) cnt++;
            if (cnt <= bestCount) {
                bestCount = cnt;
                best = s;
            }
        }
        return best;
    }
}
