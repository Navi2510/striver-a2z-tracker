import java.util.*;

class Main {
    public static void main(String[] args) {
        // Step 1: 4 nodes, edges (undirected)
        int V = 4;
        int[][] edges = {{0, 1}, {0, 2}, {1, 2}, {2, 3}};

        // Step 2: degree = kitne edges node se jude
        int[] deg = new int[V];
        for (int[] e : edges) {
            deg[e[0]]++;
            deg[e[1]]++;
        }

        // Step 3: total degree = 2 × edges (har edge do nodes ko chhoota)
        int sum = 0;
        for (int i = 0; i < V; i++) {
            System.out.println("degree of " + i + ": " + deg[i]);
            sum += deg[i];
        }
        System.out.println("sum of degrees: " + sum + " = 2 x " + edges.length);
    }
}
