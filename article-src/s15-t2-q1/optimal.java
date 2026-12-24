import java.util.*;

class Solution {
    public int findCircleNum(int[][] isConnected) {
        int n = isConnected.length, count = 0;
        boolean[] vis = new boolean[n];

        // Step 1: har unvisited city se DFS → ek province
        for (int i = 0; i < n; i++) {
            if (!vis[i]) {
                count++;
                dfs(i, isConnected, vis);
            }
        }
        return count;
    }

    private void dfs(int u, int[][] g, boolean[] vis) {
        // Step 2: city mark, phir uske saare jude cities
        vis[u] = true;
        for (int v = 0; v < g.length; v++) {
            if (g[u][v] == 1 && !vis[v]) dfs(v, g, vis);
        }
    }
}
