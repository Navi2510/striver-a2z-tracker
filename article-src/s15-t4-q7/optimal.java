import java.util.*;

class Solution {
    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
        for (int[] f : flights) adj.get(f[0]).add(new int[] {f[1], f[2]});

        // Step 1: queue me {stops, node, cost}; stops har level pe +1 → stops ke order me (heap nahi chahiye)
        int[] cost = new int[n];
        Arrays.fill(cost, Integer.MAX_VALUE);
        cost[src] = 0;
        Queue<int[]> q = new LinkedList<>();
        q.add(new int[] {0, src, 0});

        while (!q.isEmpty()) {
            int[] t = q.poll();
            int stops = t[0], u = t[1], c = t[2];

            if (stops > k) continue;   // Step 2: k se zyada beech ke stops nahi

            // Step 3: sasta mila to update (stops ke saath)
            for (int[] e : adj.get(u)) {
                if (c + e[1] < cost[e[0]]) {
                    cost[e[0]] = c + e[1];
                    q.add(new int[] {stops + 1, e[0], cost[e[0]]});
                }
            }
        }
        return cost[dst] == Integer.MAX_VALUE ? -1 : cost[dst];
    }
}
