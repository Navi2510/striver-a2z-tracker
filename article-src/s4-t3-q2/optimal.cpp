class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int n = matrix.size(), m = matrix[0].size();

        int low = 0, high = n * m - 1;   // Step 1: matrix = ek sorted array (index 0..n*m-1)
        while (low <= high) {
            int mid = low + (high - low) / 2;

            int row = mid / m, col = mid % m;              // Step 2: 1D index → (row, col): 6 → (1, 2)
            if (matrix[row][col] == target) return true;   // mila
            if (matrix[row][col] < target)
                low = mid + 1;   // chhota → right
            else
                high = mid - 1;   // bada → left
        }

        return false;
    }
};
