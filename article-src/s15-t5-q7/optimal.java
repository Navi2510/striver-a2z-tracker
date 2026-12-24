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
    public int removeStones(int[][] stones) {
        // Step 1: rows aur columns ko nodes banao: row r → r, column c → maxRow + 1 + c
        int maxRow = 0, maxCol = 0;
        for (int[] s : stones) {
            maxRow = Math.max(maxRow, s[0]);
            maxCol = Math.max(maxCol, s[1]);
        }
        DSU d = new DSU(maxRow + maxCol + 2);
        Set<Integer> used = new HashSet<>();

        // Step 2: har stone apni row aur column ko jodta
        for (int[] s : stones) {
            int r = s[0], c = maxRow + 1 + s[1];
            d.unite(r, c);
            used.add(r);
            used.add(c);
        }

        // Step 3: groups = used nodes me alag roots
        int comps = 0;
        for (int x : used)
            if (d.find(x) == x) comps++;
        return stones.length - comps;
    }
}
