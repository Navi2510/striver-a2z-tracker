import java.util.*;

class Solution {
    private boolean canColor(int node, int c, List<List<Integer>> adj, int[] color) {
        for (int nb : adj.get(node)) if (color[nb] == c) return false;   // a neighbour already has c
        return true;
    }
    private boolean solve(int node, int v, int m, List<List<Integer>> adj, int[] color) {
        if (node == v) return true;                            // every vertex got a colour
        for (int c = 1; c <= m; c++) {
            if (canColor(node, c, adj, color)) {
                color[node] = c;
                if (solve(node + 1, v, m, adj, color)) return true;
                color[node] = 0;                               // backtrack
            }
        }
        return false;
    }
    public boolean graphColoring(int v, int[][] edges, int m) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < v; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) { adj.get(e[0]).add(e[1]); adj.get(e[1]).add(e[0]); }
        return solve(0, v, m, adj, new int[v]);
    }
}
