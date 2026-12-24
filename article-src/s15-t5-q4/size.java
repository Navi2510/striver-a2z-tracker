import java.util.*;

class Main {
    static int[] parent = new int[8], size = new int[8];

    static int find(int x) {
        if (parent[x] == x) return x;
        return parent[x] = find(parent[x]);   // path compression
    }

    // chhota group (kam size) bade group ke neeche; size jod do
    static void unionBySize(int u, int v) {
        int a = find(u), b = find(v);
        if (a == b) return;
        if (size[a] < size[b]) {
            parent[a] = b;
            size[b] += size[a];
        } else {
            parent[b] = a;
            size[a] += size[b];
        }
    }

    public static void main(String[] args) {
        for (int i = 1; i <= 7; i++) {
            parent[i] = i;
            size[i] = 1;
        }
        unionBySize(1, 2);
        unionBySize(2, 3);
        unionBySize(4, 5);
        unionBySize(6, 7);
        unionBySize(5, 6);
        System.out.println("3 and 7 same? " + (find(3) == find(7)));
        unionBySize(3, 7);
        System.out.println("3 and 7 same? " + (find(3) == find(7)));
        System.out.println("root of 7: " + find(7));
    }
}
