import java.util.*;

class Solution {
    private boolean canColor(int node, int c, List<List<Integer>> adj, int[] color) {
        for (int nb : adj.get(node))
            if (color[nb] == c) return false;   // kisi neighbour ke paas ye colour → nahi
        return true;
    }

    private boolean solve(int node, int v, int m, List<List<Integer>> adj, int[] color) {
        if (node == v) return true;   // base case: sab vertices rang gaye

        for (int c = 1; c <= m; c++) {   // Step 1: har colour try

            if (canColor(node, c, adj, color)) {   // Step 2: safe ho to rango
                color[node] = c;
                if (solve(node + 1, v, m, adj, color)) return true;   // agla vertex; chal gaya to true

                color[node] = 0;   // Step 3: backtrack
            }
        }

        return false;
    }

    public boolean graphColoring(int v, int[][] edges, int m) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < v; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {   // adjacency list (dono taraf)
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }

        return solve(0, v, m, adj, new int[v]);
    }
}
