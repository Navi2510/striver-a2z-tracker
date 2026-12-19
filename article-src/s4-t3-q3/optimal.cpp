class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int n = matrix.size(), m = matrix[0].size();
        int row = 0, col = m - 1;                     // top-right corner
        while (row < n && col >= 0) {
            if (matrix[row][col] == target) return true;
            if (matrix[row][col] < target) row++;     // everything left in this row is smaller
            else col--;                               // everything below in this column is bigger
        }
        return false;
    }
};
