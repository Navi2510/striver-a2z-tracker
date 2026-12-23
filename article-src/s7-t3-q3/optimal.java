import java.util.*;

class Solution {
    private void solve(int col, char[][] b, boolean[] rowUsed, boolean[] lowerDiag, boolean[] upperDiag, List<List<String>> ans) {
        int n = b.length;
        if (col == n) {   // base case: board save
            List<String> board = new ArrayList<>();
            for (char[] row : b) board.add(new String(row));
            ans.add(board);
            return;
        }

        for (int row = 0; row < n; row++) {   // Step 1: is column ki har row

            // Step 2: O(1) check: row, "/" (row+col), "\\" (n-1+col-row)
            if (!rowUsed[row] && !lowerDiag[row + col] && !upperDiag[n - 1 + col - row]) {
                b[row][col] = 'Q';
                // teeno mark
                rowUsed[row] = lowerDiag[row + col] = upperDiag[n - 1 + col - row] = true;
                solve(col + 1, b, rowUsed, lowerDiag, upperDiag, ans);   // agla column
                b[row][col] = '.';

                // Step 3: backtrack: unmark
                rowUsed[row] = lowerDiag[row + col] = upperDiag[n - 1 + col - row] = false;
            }
        }
    }

    public List<List<String>> solveNQueens(int n) {
        char[][] b = new char[n][n];
        for (char[] row : b) Arrays.fill(row, '.');
        List<List<String>> ans = new ArrayList<>();
        solve(0, b, new boolean[n], new boolean[2 * n - 1], new boolean[2 * n - 1], ans);
        return ans;
    }
}
