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
    public int largestIsland(int[][] grid) {
        int n = grid.length;
        DSU d = new DSU(n * n);
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};

        // Step 1: saare 1s ko unke padosi 1s se jodo → har island ek group (size ke saath)
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) continue;
                for (int k = 0; k < 4; k++) {
                    int x = r + dr[k], y = c + dc[k];
                    if (x >= 0 && x < n && y >= 0 && y < n && grid[x][y] == 1) d.unite(r * n + c, x * n + y);
                }
            }

        // Step 2: har 0: alag-alag padosi islands ke size jodo + 1
        int best = 0;
        for (int r = 0; r < n; r++)
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 1) continue;
                Set<Integer> roots = new HashSet<>();
                for (int k = 0; k < 4; k++) {
                    int x = r + dr[k], y = c + dc[k];
                    if (x >= 0 && x < n && y >= 0 && y < n && grid[x][y] == 1) roots.add(d.find(x * n + y));
                }
                int total = 1;
                for (int root : roots) total += d.size[root];
                best = Math.max(best, total);
            }

        // Step 3: koi 0 nahi ho to sabse bada island hi answer
        for (int i = 0; i < n * n; i++)
            if (d.find(i) == i && grid[i / n][i % n] == 1) best = Math.max(best, d.size[i]);
        return best;
    }
}
