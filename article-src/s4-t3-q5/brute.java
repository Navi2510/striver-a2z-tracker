import java.util.*;

class Solution {
    public int median(int[][] mat) {
        int n = mat.length, m = mat[0].length;
        int[] all = new int[n * m];
        int k = 0;
        for (int[] row : mat) for (int v : row) all[k++] = v;   // flatten
        Arrays.sort(all);
        return all[(n * m) / 2];                      // n*m is odd
    }
}
