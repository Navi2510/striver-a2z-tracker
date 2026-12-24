import java.util.*;

class Main {
    static int[] parent = new int[8], rank = new int[8];

    static int find(int x) {
        if (parent[x] == x) return x;
        return parent[x] = find(parent[x]);   // path compression
    }

    // chhoti rank wala root, badi rank wale ke neeche; barabar → rank + 1
    static void unionByRank(int u, int v) {
        int a = find(u), b = find(v);
        if (a == b) return;
        if (rank[a] < rank[b]) parent[a] = b;
        else if (rank[b] < rank[a]) parent[b] = a;
        else {
            parent[b] = a;
            rank[a]++;
        }
    }

    public static void main(String[] args) {
        for (int i = 1; i <= 7; i++) parent[i] = i;
        unionByRank(1, 2);
        unionByRank(2, 3);
        unionByRank(4, 5);
        unionByRank(6, 7);
        unionByRank(5, 6);
        System.out.println("3 and 7 same? " + (find(3) == find(7)));
        unionByRank(3, 7);
        System.out.println("3 and 7 same? " + (find(3) == find(7)));
        System.out.println("root of 7: " + find(7));
    }
}
