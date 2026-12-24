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
    public List<Integer> numOfIslands(int n, int m, int[][] operators) {
        DSU d = new DSU(n * m);
        boolean[][] land = new boolean[n][m];
        int cnt = 0;
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        List<Integer> res = new ArrayList<>();

        for (int[] op : operators) {
            int r = op[0], c = op[1];

            // Step 1: pehle se land → count same
            if (land[r][c]) {
                res.add(cnt);
                continue;
            }

            // Step 2: naya land = naya island
            land[r][c] = true;
            cnt++;

            // Step 3: har land padosi se jodo; alag group tha → do islands ek hue (cnt − 1)
            for (int k = 0; k < 4; k++) {
                int x = r + dr[k], y = c + dc[k];
                if (x >= 0 && x < n && y >= 0 && y < m && land[x][y])
                    if (d.unite(r * m + c, x * m + y)) cnt--;
            }
            res.add(cnt);
        }
        return res;
    }
}
