import java.util.*;

class Solution {
    public int median(int[][] mat) {
        int n = mat.length, m = mat[0].length;
        int[] all = new int[n * m];
        int k = 0;

        for (int[] row : mat)

            for (int v : row) all[k++] = v;   // Step 1: flatten

        Arrays.sort(all);   // Step 2: sort

        return all[(n * m) / 2];   // Step 3: beech wala (n*m odd)
    }
}
