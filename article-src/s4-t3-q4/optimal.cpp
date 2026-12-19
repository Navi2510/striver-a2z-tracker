class Solution {
    // row index of the largest value in column col
    int maxRow(vector<vector<int>>& mat, int col) {
        int best = 0;
        for (int i = 1; i < (int) mat.size(); i++)
            if (mat[i][col] > mat[best][col]) best = i;
        return best;
    }
public:
    vector<int> findPeakGrid(vector<vector<int>>& mat) {
        int m = mat[0].size();
        int low = 0, high = m - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            int row = maxRow(mat, mid);               // biggest in its column: beats up and down
            int left = mid - 1 >= 0 ? mat[row][mid - 1] : -1;
            int right = mid + 1 < m ? mat[row][mid + 1] : -1;
            int v = mat[row][mid];
            if (v > left && v > right) return {row, mid};
            if (v < left) high = mid - 1;             // bigger neighbour on the left: peak there
            else low = mid + 1;                       // otherwise climb right
        }
        return {-1, -1};
    }
};
