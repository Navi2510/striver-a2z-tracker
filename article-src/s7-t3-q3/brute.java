import java.util.*;

class Solution {
    private boolean isSafe(char[][] b, int row, int col) {
        int n = b.length;
        // same row me left
        for (int c = col - 1; c >= 0; c--)
            if (b[row][c] == 'Q') return false;
        // upper-left diagonal
        for (int r = row - 1, c = col - 1; r >= 0 && c >= 0; r--, c--)
            if (b[r][c] == 'Q') return false;
        // lower-left diagonal
        for (int r = row + 1, c = col - 1; r < n && c >= 0; r++, c--)
            if (b[r][c] == 'Q') return false;
        return true;
    }

    private void solve(int col, char[][] b, List<List<String>> ans) {
        int n = b.length;
        if (col == n) {   // base case: har column me queen → board save
            List<String> board = new ArrayList<>();
            for (char[] row : b) board.add(new String(row));
            ans.add(board);
            return;
        }

        for (int row = 0; row < n; row++) {   // Step 1: is column ki har row

            if (isSafe(b, row, col)) {   // Step 2: safe ho to queen rakho
                b[row][col] = 'Q';
                solve(col + 1, b, ans);   // agla column

                b[row][col] = '.';   // Step 3: backtrack
            }
        }
    }

    public List<List<String>> solveNQueens(int n) {
        char[][] b = new char[n][n];
        for (char[] row : b) Arrays.fill(row, '.');
        List<List<String>> ans = new ArrayList<>();
        solve(0, b, ans);
        return ans;
    }
}
