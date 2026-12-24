import java.util.*;

class Solution {
    public boolean isBipartite(int[][] graph) {
        int n = graph.length;
        int[] color = new int[n];
        Arrays.fill(color, -1);

        // Step 1: har component BFS se 2 rang me rango
        for (int s = 0; s < n; s++) {
            if (color[s] != -1) continue;
            Queue<Integer> q = new LinkedList<>();
            q.add(s);
            color[s] = 0;
            while (!q.isEmpty()) {
                int u = q.poll();
                for (int v : graph[u]) {
                    if (color[v] == -1) {
                        color[v] = 1 - color[u];   // Step 2: padosi ko ulta rang
                        q.add(v);
                    } else if (color[v] == color[u]) {
                        return false;   // Step 3: padosi ka same rang → bipartite nahi
                    }
                }
            }
        }
        return true;
    }
}
