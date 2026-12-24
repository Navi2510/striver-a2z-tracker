import java.util.*;

class Main {
    // spanning tree = V − 1 edges jo saare V nodes ko jodein (cycle nahi)
    static boolean isSpanningTree(int V, int[][] chosen) {
        if (chosen.length != V - 1) return false;
        int[] parent = new int[V];
        for (int i = 0; i < V; i++) parent[i] = i;
        for (int[] e : chosen) {
            int a = find(parent, e[0]), b = find(parent, e[1]);
            if (a == b) return false;   // cycle ban gayi
            parent[a] = b;
        }
        return true;   // V − 1 edges, cycle nahi → sab jude
    }

    static int find(int[] p, int x) {
        while (p[x] != x) x = p[x];
        return x;
    }

    static int weight(int[][] chosen) {
        int s = 0;
        for (int[] e : chosen) s += e[2];
        return s;
    }

    public static void main(String[] args) {
        int V = 4;
        int[][] a = {{0, 1, 1}, {1, 2, 2}, {2, 3, 1}};   // ek spanning tree
        int[][] b = {{0, 1, 1}, {0, 2, 4}, {2, 3, 1}};   // doosra spanning tree
        int[][] c = {{0, 1, 1}, {1, 2, 2}, {0, 2, 4}};   // cycle, 3 chhoot gaya
        System.out.println("a: " + isSpanningTree(V, a) + ", weight " + weight(a));
        System.out.println("b: " + isSpanningTree(V, b) + ", weight " + weight(b));
        System.out.println("c: " + isSpanningTree(V, c));
    }
}
