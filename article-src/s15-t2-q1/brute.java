import java.util.*;

class Solution {
    public int findCircleNum(int[][] isConnected) {
        int n = isConnected.length, count = 0;
        boolean[] vis = new boolean[n];

        for (int i = 0; i < n; i++) {
            if (vis[i]) continue;

            // Step 1: naya city mila → naya province, BFS se poora group mark
            count++;
            Queue<Integer> q = new LinkedList<>();
            q.add(i);
            vis[i] = true;
            while (!q.isEmpty()) {
                int u = q.poll();
                for (int v = 0; v < n; v++) {
                    if (isConnected[u][v] == 1 && !vis[v]) {   // matrix row = neighbours
                        vis[v] = true;
                        q.add(v);
                    }
                }
            }
        }
        return count;
    }
}
