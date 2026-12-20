class Solution {
public:
    // queens are placed column by column from the left, so only the left side can attack
    bool isSafe(vector<string>& b, int row, int col) {
        int n = b.size();
        for (int c = col - 1; c >= 0; c--) if (b[row][c] == 'Q') return false;                 // same row, left
        for (int r = row - 1, c = col - 1; r >= 0 && c >= 0; r--, c--) if (b[r][c] == 'Q') return false;   // upper-left
        for (int r = row + 1, c = col - 1; r < n && c >= 0; r++, c--) if (b[r][c] == 'Q') return false;    // lower-left
        return true;
    }
    void solve(int col, vector<string>& b, vector<vector<string>>& ans) {
        int n = b.size();
        if (col == n) { ans.push_back(b); return; }            // one queen in every column
        for (int row = 0; row < n; row++) {
            if (isSafe(b, row, col)) {
                b[row][col] = 'Q';
                solve(col + 1, b, ans);
                b[row][col] = '.';                             // backtrack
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
