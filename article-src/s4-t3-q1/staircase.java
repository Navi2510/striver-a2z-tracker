class Solution {
    public int rowWithMax1s(int[][] mat) {
        int n = mat.length, m = mat[0].length;
        int col = m - 1, index = -1;                  // start at the top-right corner
        for (int i = 0; i < n; i++) {
            while (col >= 0 && mat[i][col] == 1) {    // walk left over 1s
                col--;
                index = i;                            // row i has more 1s than any row above
            }
        }
        return index;
    }
}
