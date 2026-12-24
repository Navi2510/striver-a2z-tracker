import java.util.*;

class DSU {
    int[] parent, size;

    DSU(int n) {
        parent = new int[n];
        size = new int[n];
        for (int i = 0; i < n; i++) {
            parent[i] = i;
            size[i] = 1;
        }
    }

    // root dhoondo + path compression (raaste ke sab seedha root se jud jaate)
    int find(int x) {
        if (parent[x] == x) return x;
        return parent[x] = find(parent[x]);
    }

    // chhota group bade ke neeche; pehle se same group → false
    boolean unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return false;
        if (size[a] < size[b]) {
            int t = a;
            a = b;
            b = t;
        }
        parent[b] = a;
        size[a] += size[b];
        return true;
    }
}

class Solution {
    public int spanningTree(int V, int[][] edges) {
        // Step 1: edges weight ke hisaab se sort (sasta pehle)
        int[][] es = edges.clone();
        Arrays.sort(es, (a, b) -> a[2] - b[2]);

        // Step 2: har edge: alag groups jodta → lo; same group → cycle, chhodo
        DSU d = new DSU(V);
        int sum = 0;
        for (int[] e : es)
            if (d.unite(e[0], e[1])) sum += e[2];
        return sum;
    }
}
