import java.util.*;

class Solution {
    public int[][] floydWarshall(int[][] mat) {
        int n = mat.length;
        final int INF = (int) 1e9;
        int[][] d = new int[n][n];

        // Step 1: −1 (edge nahi) → ∞
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) d[i][j] = (mat[i][j] == -1 && i != j) ? INF : (i == j ? 0 : mat[i][j]);

        // Step 2: har node k ko "beech ka stop" maan ke try karo: i → k → j
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (d[i][k] < INF && d[k][j] < INF && d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];

        // Step 3: ∞ wapas −1
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)
                if (d[i][j] >= INF) d[i][j] = -1;
        return d;
    }
}
