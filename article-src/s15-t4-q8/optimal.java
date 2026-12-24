import java.util.*;

class Solution {
    public int networkDelayTime(int[][] times, int n, int k) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());
        for (int[] t : times) adj.get(t[0]).add(new int[] {t[1], t[2]});

        // Step 1: Dijkstra from k
        int[] dist = new int[n + 1];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[k] = 0;
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);
        pq.add(new int[] {0, k});
        while (!pq.isEmpty()) {
            int[] t = pq.poll();
            if (t[0] > dist[t[1]]) continue;
            for (int[] e : adj.get(t[1]))
                if (t[0] + e[1] < dist[e[0]]) {
                    dist[e[0]] = t[0] + e[1];
                    pq.add(new int[] {dist[e[0]], e[0]});
                }
        }

        // Step 2: signal sab tak tab pahunchega jab sabse door wala pahunche
        int ans = 0;
        for (int i = 1; i <= n; i++) {
            if (dist[i] == Integer.MAX_VALUE) return -1;
            ans = Math.max(ans, dist[i]);
        }
        return ans;
    }
}
