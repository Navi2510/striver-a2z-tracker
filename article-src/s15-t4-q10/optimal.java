import java.util.*;

class Solution {
    public int minimumMultiplications(int[] arr, int start, int end) {
        final int MOD = 100000;
        if (start == end) return 0;

        // Step 1: numbers 0..99999 = nodes; har multiplication = 1 step → BFS
        int[] dist = new int[MOD];
        Arrays.fill(dist, -1);
        dist[start] = 0;
        Queue<Integer> q = new LinkedList<>();
        q.add(start);

        while (!q.isEmpty()) {
            int x = q.poll();

            // Step 2: har arr value se multiply → naya node
            for (int a : arr) {
                int y = (int) ((long) x * a % MOD);
                if (dist[y] == -1) {
                    dist[y] = dist[x] + 1;
                    if (y == end) return dist[y];
                    q.add(y);
                }
            }
        }
        return -1;
    }
}
