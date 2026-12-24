import java.util.*;

class Solution {
    public int[] bellmanFord(int V, int[][] edges, int src) {
        final int INF = 100000000;
        int[] dist = new int[V];
        Arrays.fill(dist, INF);
        dist[src] = 0;

        // Step 1: V − 1 rounds → har shortest path me max V − 1 edges
        for (int round = 0; round < V - 1; round++) {
            for (int[] e : edges) {
                if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
            }
        }

        // Step 2: V-th round me bhi kuch ghata → negative cycle
        for (int[] e : edges) {
            if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) return new int[] {-1};
        }
        return dist;
    }
}
