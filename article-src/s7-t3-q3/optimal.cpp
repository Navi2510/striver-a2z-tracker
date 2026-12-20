class Solution {
public:
    void solve(int col, vector<string>& b, vector<bool>& rowUsed, vector<bool>& lowerDiag, vector<bool>& upperDiag, vector<vector<string>>& ans) {
        int n = b.size();
        if (col == n) { ans.push_back(b); return; }
        for (int row = 0; row < n; row++) {
            // row + col is the same along a "/" diagonal, n-1 + col - row along a "\" diagonal
            if (!rowUsed[row] && !lowerDiag[row + col] && !upperDiag[n - 1 + col - row]) {
                b[row][col] = 'Q';
                rowUsed[row] = lowerDiag[row + col] = upperDiag[n - 1 + col - row] = true;
                solve(col + 1, b, rowUsed, lowerDiag, upperDiag, ans);
                b[row][col] = '.';                             // backtrack
                rowUsed[row] = lowerDiag[row + col] = upperDiag[n - 1 + col - row] = false;
            }
        }
    }
    vector<vector<string>> solveNQueens(int n) {
        vector<string> b(n, string(n, '.'));
        vector<bool> rowUsed(n, false), lowerDiag(2 * n - 1, false), upperDiag(2 * n - 1, false);
        vector<vector<string>> ans;
        solve(0, b, rowUsed, lowerDiag, upperDiag, ans);
        return ans;
    }
};
