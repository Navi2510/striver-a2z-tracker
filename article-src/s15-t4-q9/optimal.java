import java.util.*;

class Solution {
    public int countPaths(int n, int[][] roads) {
        final int MOD = 1_000_000_007;
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] r : roads) {
            adj.get(r[0]).add(new int[] {r[1], r[2]});
            adj.get(r[1]).add(new int[] {r[0], r[2]});
        }

        // Step 1: Dijkstra (long, time bade ho sakte) + ways[]
        long[] dist = new long[n];
        Arrays.fill(dist, Long.MAX_VALUE);
        int[] ways = new int[n];
        dist[0] = 0;
        ways[0] = 1;
        PriorityQueue<long[]> pq = new PriorityQueue<>((a, b) -> Long.compare(a[0], b[0]));
        pq.add(new long[] {0, 0});

        while (!pq.isEmpty()) {
            long[] t = pq.poll();
            long d = t[0];
            int u = (int) t[1];
            if (d > dist[u]) continue;
            for (int[] e : adj.get(u)) {
                long nd = d + e[1];
                if (nd < dist[e[0]]) {
                    // Step 2: naya chhota raasta → ways utne hi jitne u tak
                    dist[e[0]] = nd;
                    ways[e[0]] = ways[u];
                    pq.add(new long[] {nd, e[0]});
                } else if (nd == dist[e[0]]) {
                    // Step 3: barabar ka dusra raasta → ways jodo
                    ways[e[0]] = (ways[e[0]] + ways[u]) % MOD;
                }
            }
        }
        return ways[n - 1];
    }
}
