class Solution {
public:
    bool isSafe(vector<string>& b, int row, int col) {
        int n = b.size();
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

    void solve(int col, vector<string>& b, vector<vector<string>>& ans) {
        int n = b.size();
        if (col == n) {   // base case: har column me queen → board save
            ans.push_back(b);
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

    vector<vector<string>> solveNQueens(int n) {
        vector<string> b(n, string(n, '.'));
        vector<vector<string>> ans;
        solve(0, b, ans);
        return ans;
    }
};
