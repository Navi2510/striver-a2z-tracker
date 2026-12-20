import java.util.*;

class Solution {
    private boolean isValid(char[][] b, int row, int col, char d) {
        for (int i = 0; i < 9; i++) {
            if (b[row][i] == d) return false;                  // same row
            if (b[i][col] == d) return false;                  // same column
            if (b[3 * (row / 3) + i / 3][3 * (col / 3) + i % 3] == d) return false;   // same 3x3 box
        }
        return true;
    }
    private boolean solve(char[][] b) {
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (b[r][c] != '.') continue;                  // already filled
                for (char d = '1'; d <= '9'; d++) {
                    if (isValid(b, r, c, d)) {
                        b[r][c] = d;
                        if (solve(b)) return true;             // rest of the board worked
                        b[r][c] = '.';                         // backtrack
                    }
                }
                return false;                                  // no digit fits this cell
            }
        }
        return true;                                           // no empty cell left
    }
    public void solveSudoku(char[][] board) {
        solve(board);
    }
}
