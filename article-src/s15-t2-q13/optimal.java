import java.util.*;

class Solution {
    public boolean isBipartite(int[][] graph) {
        int[] color = new int[graph.length];
        Arrays.fill(color, -1);

        // Step 1: har component DFS se rango
        for (int s = 0; s < graph.length; s++) {
            if (color[s] == -1 && !dfs(s, 0, graph, color)) return false;
        }
        return true;
    }

    private boolean dfs(int u, int c, int[][] g, int[] color) {
        color[u] = c;
        for (int v : g[u]) {
            // Step 2: unrangi → ulta rang dekar andar
            if (color[v] == -1) {
                if (!dfs(v, 1 - c, g, color)) return false;
            } else if (color[v] == c) {
                return false;   // Step 3: same rang ka padosi → conflict
            }
        }
        return true;
    }
}
