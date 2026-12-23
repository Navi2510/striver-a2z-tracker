import java.util.*;

class Solution {
    private boolean isValid(char[][] b, int row, int col, char d) {
        for (int i = 0; i < 9; i++) {
            if (b[row][i] == d) return false;   // same row
            if (b[i][col] == d) return false;   // same column
            // same 3x3 box: (3*(r/3) + i/3, 3*(c/3) + i%3)
            if (b[3 * (row / 3) + i / 3][3 * (col / 3) + i % 3] == d) return false;
        }

        return true;
    }

    private boolean solve(char[][] b) {
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (b[r][c] != '.') continue;   // Step 1: pehla khaali cell dhoondo

                for (char d = '1'; d <= '9'; d++) {   // Step 2: 1-9 try
                    if (isValid(b, r, c, d)) {        // valid → rakho
                        b[r][c] = d;
                        if (solve(b)) return true;   // baaki board solve hua → done

                        b[r][c] = '.';   // Step 3: backtrack
                    }
                }

                return false;   // koi digit fit nahi → pichhli choice galat
            }
        }

        return true;   // koi khaali cell nahi → solved
    }

    public void solveSudoku(char[][] board) {
        solve(board);
    }
}
