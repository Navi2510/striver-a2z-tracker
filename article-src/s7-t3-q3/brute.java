import java.util.*;

class Solution {
    // queens are placed column by column from the left, so only the left side can attack
    private boolean isSafe(char[][] b, int row, int col) {
        int n = b.length;
        for (int c = col - 1; c >= 0; c--) if (b[row][c] == 'Q') return false;                 // same row, left
        for (int r = row - 1, c = col - 1; r >= 0 && c >= 0; r--, c--) if (b[r][c] == 'Q') return false;   // upper-left
        for (int r = row + 1, c = col - 1; r < n && c >= 0; r++, c--) if (b[r][c] == 'Q') return false;    // lower-left
        return true;
    }
    private void solve(int col, char[][] b, List<List<String>> ans) {
        int n = b.length;
        if (col == n) {                                        // one queen in every column
            List<String> board = new ArrayList<>();
            for (char[] row : b) board.add(new String(row));
            ans.add(board);
            return;
        }
        for (int row = 0; row < n; row++) {
            if (isSafe(b, row, col)) {
                b[row][col] = 'Q';
                solve(col + 1, b, ans);
                b[row][col] = '.';                             // backtrack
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
