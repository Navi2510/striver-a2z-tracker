import java.util.*;

class Solution {
    public int spanningTree(int V, int[][] edges) {
        int[][] w = new int[V][V];
        for (int[] row : w) Arrays.fill(row, Integer.MAX_VALUE);
        for (int[] e : edges) {
            w[e[0]][e[1]] = Math.min(w[e[0]][e[1]], e[2]);
            w[e[1]][e[0]] = Math.min(w[e[1]][e[0]], e[2]);
        }

        // Step 1: key[v] = tree se v tak ka sabse sasta edge
        int[] key = new int[V];
        Arrays.fill(key, Integer.MAX_VALUE);
        key[0] = 0;
        boolean[] inTree = new boolean[V];
        int sum = 0;

        for (int k = 0; k < V; k++) {
            // Step 2: tree ke bahar sabse chhota key wala (O(V) scan)
            int u = -1;
            for (int i = 0; i < V; i++)
                if (!inTree[i] && (u == -1 || key[i] < key[u])) u = i;
            inTree[u] = true;
            sum += key[u];

            // Step 3: u ke edges se bahar walon ki key sasti karo
            for (int v = 0; v < V; v++)
                if (!inTree[v] && w[u][v] < key[v]) key[v] = w[u][v];
        }
        return sum;
    }
}
