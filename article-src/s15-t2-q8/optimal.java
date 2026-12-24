import java.util.*;

class Solution {
    public void solve(char[][] board) {
        int n = board.length, m = board[0].length;
        boolean[][] safe = new boolean[n][m];

        // Step 1: border pe jo 'O' hai, unse DFS → ye aur inse jude 'O' bach jaayenge
        for (int i = 0; i < n; i++) {
            dfs(board, i, 0, safe);
            dfs(board, i, m - 1, safe);
        }
        for (int j = 0; j < m; j++) {
            dfs(board, 0, j, safe);
            dfs(board, n - 1, j, safe);
        }

        // Step 2: jo 'O' safe nahi → ghira hua → 'X'
        for (int i = 0; i < n; i++)
            for (int j = 0; j < m; j++)
                if (board[i][j] == 'O' && !safe[i][j]) board[i][j] = 'X';
    }

    private void dfs(char[][] b, int r, int c, boolean[][] safe) {
        if (r < 0 || r >= b.length || c < 0 || c >= b[0].length || b[r][c] != 'O' || safe[r][c]) return;
        safe[r][c] = true;
        dfs(b, r + 1, c, safe);
        dfs(b, r - 1, c, safe);
        dfs(b, r, c + 1, safe);
        dfs(b, r, c - 1, safe);
    }
}
