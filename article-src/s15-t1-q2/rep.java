import java.util.*;

class Main {
    public static void main(String[] args) {
        int V = 4;
        int[][] edges = {{0, 1}, {0, 2}, {1, 2}, {2, 3}};

        // Step 1: adjacency matrix → mat[u][v] = 1 agar edge hai (V × V space)
        int[][] mat = new int[V][V];
        for (int[] e : edges) {
            mat[e[0]][e[1]] = 1;
            mat[e[1]][e[0]] = 1;
        }
        System.out.println("matrix:");
        for (int[] row : mat) System.out.println(Arrays.toString(row));

        // Step 2: adjacency list → har node ke neighbours ki list (V + 2E space)
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);
        }
        System.out.println("list:");
        for (int i = 0; i < V; i++) System.out.println(i + " -> " + adj.get(i));
    }
}
