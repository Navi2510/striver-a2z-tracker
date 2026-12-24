import java.util.*;

class Main {
    static void dfs(int u, List<List<Integer>> adj, boolean[] vis) {
        vis[u] = true;
        for (int v : adj.get(u))
            if (!vis[v]) dfs(v, adj, vis);
    }

    public static void main(String[] args) {
        // Step 1: 7 nodes, teen alag tukde: {0,1,2}, {3,4}, {5}… 6 akela
        int V = 7;
        int[][] edges = {{0, 1}, {1, 2}, {3, 4}, {5, 6}};
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }

        // Step 2: har unvisited node se naya traversal = naya component
        boolean[] vis = new boolean[V];
        int components = 0;
        for (int i = 0; i < V; i++) {
            if (!vis[i]) {
                components++;
                dfs(i, adj, vis);
            }
        }
        System.out.println("components: " + components);
    }
}
